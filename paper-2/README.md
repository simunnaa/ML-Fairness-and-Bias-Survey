# Paper 2 · FairSHAP on COMPAS

P16 · Zhu, Bian and You (2026), [FairSHAP: Preprocessing for Fairness Through Attribution-Based Data Augmentation](https://proceedings.mlr.press/v300/zhu26b.html), AISTATS, PMLR 300, pp. 2773–2781.

We reproduce the **COMPAS (sex)** baseline and FairSHAP rows in [Table 1](https://raw.githubusercontent.com/mlresearch/v300/main/assets/zhu26b/zhu26b.pdf). The survey index highlights Adult for P16. This run uses the same paper’s COMPAS experiment. It does not cover the remaining datasets or competing methods.

## Run 02 · Table 1 comparison

All 7,214 records served once as held-out examples. Across five folds, 598 fits passed independent checks of all five metrics within 0.0000001. Histories for the first three folds also match the earlier partial run byte for byte.

The table gives published mean ± reported SD and reproduced mean ± sample SD in fractions. Difference is reproduced mean minus published mean and uses unrounded run values. Published values are available to four decimals.

| Model | Metric | Published | Reproduced | Difference |
| --- | --- | ---: | ---: | ---: |
| Baseline | accuracy | 0.6698 ± 0.0051 | 0.6698 ± 0.0057 | +0.00001 |
| Baseline | DR | 0.0883 ± 0.0064 | 0.0883 ± 0.0072 | +0.00001 |
| Baseline | DP | 0.1548 ± 0.0241 | 0.1548 ± 0.0269 | +0.00003 |
| Baseline | EO | 0.1243 ± 0.0510 | 0.1243 ± 0.0570 | -0.00002 |
| Baseline | PQP | 0.0492 ± 0.0084 | 0.0492 ± 0.0094 | -0.00003 |
| FairSHAP | accuracy | 0.6609 ± 0.0106 | 0.6572 ± 0.0066 | -0.00371 |
| FairSHAP | DR | 0.0629 ± 0.0091 | 0.0641 ± 0.0055 | +0.00116 |
| FairSHAP | DP | 0.1326 ± 0.0407 | 0.1449 ± 0.0204 | +0.01230 |
| FairSHAP | EO | 0.0985 ± 0.0603 | 0.1080 ± 0.0525 | +0.00954 |
| FairSHAP | PQP | 0.0452 ± 0.0383 | 0.0287 ± 0.0186 | -0.01652 |

![FairSHAP changes by fold and published comparison](runs/02/changes.png)

### What reproduced

All five baseline means match at four decimals. FairSHAP lowered discriminative risk in all five folds, by 2.42 percentage points on average against 2.54 published. Accuracy fell in every fold, by 1.26 points on average against 0.89 published.

All three group gaps narrowed on average. DP and EO each widened in two folds. Fold 5 alone saw an 8.21-point EO reduction, so the average EO improvement depends heavily on that fold. The largest departure from Table 1 was the FairSHAP precision gap, 1.65 points below the published value.

The authors’ notebook uses sample SD for the final rows. Using population SD instead matches all five published baseline SDs at four decimals. [The comparison](runs/02/comparison.csv) includes both conventions. That choice cannot explain differences in the means. Package versions, per-fold seed resets and nearest-neighbor tie handling may affect the SHAP rankings and retrained models. We did not isolate a cause.

[Run 02 logs and histories](runs/02/README.md) · [Fold results](runs/02/folds.csv) · [Partial run 01](runs/01/README.md)

## Reproduce the run

Use Python 3.13.7 on Windows x64 and Git. From this folder in PowerShell, use an empty destination for the external checkout and a new run ID each time.

~~~powershell
git clone https://github.com/ZhuMuMu0216/FairSHAP.git ../../FairSHAP
git -C ../../FairSHAP checkout --detach d070e24d7295d31444f64d84f932c5ece5e3456a
py -3.13 -m venv .venv
.venv/Scripts/python -m pip install -r runs/02/requirements.txt
.venv/Scripts/python -u reproduce.py ../../FairSHAP runs/03
.venv/Scripts/python compare.py runs/03
~~~

The last command repeats the audit the runner performs automatically. Run 02 used an equivalent external checkout and virtual environment. The [pinned authors’ notebook](https://github.com/ZhuMuMu0216/FairSHAP/blob/d070e24d7295d31444f64d84f932c5ece5e3456a/notebooks/main_compas_binary-sex_5fold.ipynb) supplies the protocol. The runner calls the upstream loader and FairSHAP class directly. It logs training, checks metrics independently and runs up to five folds concurrently. Keep the authors’ checkout outside this repository.

## Data and protocol

The clone supplies the [COMPAS two-year file](https://github.com/ZhuMuMu0216/FairSHAP/tree/d070e24d7295d31444f64d84f932c5ece5e3456a/dataset/compas) from [ProPublica’s analysis](https://github.com/propublica/compas-analysis). The runner verifies the LF-normalized SHA-256 recorded in settings. No separate download or row filtering is required.

- The positive class is recorded recidivism within two years (two_year_recid = 1). The comparison uses the file’s binary sex field, female 0 and male 1. Sex remains a predictor.
- The authors’ loader one-hot encodes race, charge degree, assessment type and score text. It standardizes age, three juvenile offense counts and prior count. It fits these transforms on the entire dataset before splitting, so validation features inform preprocessing. We preserve this limitation to match the notebook.
- Shuffled, non-stratified five-fold KFold uses random_state 1. Each row is held out once. We reset NumPy and Python seeds to 1 per fold. XGBoost uses version-specific defaults with one CPU thread per fit. The pinned packages document our environment, which differs from the upstream requirements.
- Fit the baseline on the training fold. Match each sex group to one nearest neighbor of the other sex within the same label, in both directions. KernelSHAP uses 2,000 weighted draws with duplicate indices removed and automatic coalition sampling. Rank feature changes with attribution above 0.05. Refit at 1, 11, 21, … changes strictly below the eligible count. Evaluate on unchanged held-out rows.
- Use the original and last saved rows per fold, as in the notebook. No step is selected by held-out performance. Report the unweighted fold mean and sample standard deviation. Changes count feature positions, so multiple changes can affect one record.

## Metric definitions

All values are fractions. Accuracy is the fraction of correct classifications. Discriminative risk (DR) averages the absolute change in predicted positive probability when flipping sex alone. Demographic parity (DP), equal opportunity (EO) and predictive quality parity (PQP) are absolute differences between groups in predicted positive rate, true positive rate and precision, respectively. Smaller gaps indicate closer agreement on that metric. DR measures model sensitivity to a feature flip and does not establish a causal effect.
