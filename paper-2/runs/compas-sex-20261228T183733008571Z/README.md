# FairSHAP • COMPAS • sex

Team 21 · Paper 2 · P16 · Google Colab · compas-sex-20261228T183733008571Z

## What changed

Across five matched folds, mean discriminative risk (DR) changed from **0.088306** to **0.064058**. DR was lower in 5 of 5 folds. Accuracy changed by **-1.261 percentage points**. The demographic parity gap changed from **0.154832** to **0.144898**.

![Test means and standard deviations compared with published values](comparison.png)

## Published and measured results

[Table 1, COMPAS (sex), Baseline and FairSHAP](https://raw.githubusercontent.com/mlresearch/v300/main/assets/zhu26b/zhu26b.pdf) · All values use the 0–1 scale. The primary run follows the released scaling procedure. Run SD is sample standard deviation across folds. Difference is the measured mean minus the printed mean.

| Method | Metric | Paper ± SD | Primary run ± SD | Difference | Train-only scaling mean |
| --- | --- | ---: | ---: | ---: | ---: |
| Baseline | ACCURACY | 0.6698 ± 0.0051 | 0.669809 ± 0.005712 | +0.000009 | 0.669809 |
| Baseline | DR | 0.0883 ± 0.0064 | 0.088306 ± 0.007161 | +0.000006 | 0.088306 |
| Baseline | DP | 0.1548 ± 0.0241 | 0.154832 ± 0.026906 | +0.000032 | 0.154832 |
| Baseline | EO | 0.1243 ± 0.0510 | 0.124285 ± 0.056994 | -0.000015 | 0.124285 |
| Baseline | PQP | 0.0492 ± 0.0084 | 0.049168 ± 0.009412 | -0.000032 | 0.049168 |
| FairSHAP | ACCURACY | 0.6609 ± 0.0106 | 0.657194 ± 0.006637 | -0.003706 | 0.655114 |
| FairSHAP | DR | 0.0629 ± 0.0091 | 0.064058 ± 0.005462 | +0.001158 | 0.066005 |
| FairSHAP | DP | 0.1326 ± 0.0407 | 0.144898 ± 0.020360 | +0.012298 | 0.146356 |
| FairSHAP | EO | 0.0985 ± 0.0603 | 0.108038 ± 0.052492 | +0.009538 | 0.127914 |
| FairSHAP | PQP | 0.0452 ± 0.0383 | 0.028676 ± 0.018645 | -0.016524 | 0.057417 |

## How to interpret the differences

All five baseline means match Table 1 at four decimals. Each FairSHAP mean differs from the published value. The largest absolute difference is FairSHAP PQP (-0.016524). The [CSV](comparison.csv) includes population SD as well. Using population SD matches 5 of five printed baseline SDs. The SD convention cannot explain mean differences.

The primary loader uses the held-out feature distribution to standardize numeric columns. The supplemental run fits a scaler on each training fold and repeats matching, attribution and fitting. The largest absolute mean change was 0.028741 for FairSHAP PQP. This isolates scaling sensitivity under the chosen seeds. Package versions, seed handling and neighbor ties could affect feature rankings. We did not determine which factors explain discrepancies with Table 1.

**Two conclusions depend on scaling.** With training-only scaling, the equal opportunity gap rose from 0.124285 to 0.127914 and the precision gap rose from 0.049168 to 0.057417. Both had narrowed under full-data scaling. Discriminative risk and demographic parity improved under both protocols, while accuracy declined.

DP, EO and PQP narrowed in 3, 3 and 4 of five folds respectively. EO changed by -1.625 points on average and by -8.207 points in fold 5. Excluding fold 5 gives +0.021 points. The folds share training records, so their SD describes variation across partitions.

![Changes in accuracy and fairness by fold](changes.png)

Accuracy is the fraction correct. DR is the mean absolute change in positive probability when flipping sex alone. DP, EO and PQP are absolute group gaps in positive prediction rate, true positive rate and precision. A lower DR does not establish a causal effect or guarantee smaller group gaps.

## Reproducibility

- The [authors’ COMPAS file](https://github.com/ZhuMuMu0216/FairSHAP/tree/d070e24d7295d31444f64d84f932c5ece5e3456a/dataset/compas) contains 7,214 records from [ProPublica](https://github.com/propublica/compas-analysis). The positive label is recorded recidivism within two years. The binary sex field (female 0, male 1) remains among the 18 predictors.
- The loader one-hot encodes race, charge degree, assessment type and score text. It standardizes age, prior count and the three juvenile offense counts. The supplemental check changes only numerical scaling.
- Shuffled, non-stratified KFold with seed 1 holds out 1,442 or 1,443 records per fold. Both variants reset NumPy and Python seeds to 1 per fold. XGBoost uses its version defaults with one CPU thread per fit.
- The [pinned implementation](https://github.com/ZhuMuMu0216/FairSHAP/tree/d070e24d7295d31444f64d84f932c5ece5e3456a) matches one nearest neighbor across sex within each label in both directions. KernelSHAP uses 2,000 weighted draws with duplicate indices removed and automatic coalition sampling. Refit at 1, 11, 21, … feature changes below the number of attributions exceeding 0.05. Use the last saved step without selecting by test performance.
- This run targets the COMPAS rows of P16. The survey index describes Adult. To repeat, run [the notebook](../../FairSHAP.ipynb) on CPU. It invokes [train.py](train.py) once for each scaling mode. Every fit is checked independently to absolute tolerance 1e-7.

## Evidence

- [Training log](training.log) and [per-fit trace](search_trace.csv) covering 1193 fits. Step 0 is the baseline. Action counts refer to feature positions, even where the upstream log calls them data points.
- [Per-fold test scores](per_fold.csv), [paired differences](fairshap_minus_baseline.csv) and [comparison](comparison.csv).
- [Primary settings](settings.json), [train-only settings](train_only/settings.json) and [package versions](requirements.txt).

## Colab verification

All nine code cells completed on a Google Colab CPU runtime with exit code 0. The 598 primary fits and 595 supplemental fits passed the notebook’s independent metric checks. Both graphs and the ZIP export passed verification. Primary and supplemental means agree with the earlier local run to six decimals. The largest difference in a fold endpoint was 1e-8 in DR.

The [executed notebook](../../FairSHAP.ipynb) contains the Colab outputs. Earlier run directories remain available for comparison.
