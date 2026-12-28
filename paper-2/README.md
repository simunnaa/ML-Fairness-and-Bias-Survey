# Paper 2 · FairSHAP

Team 21 · P16 · COMPAS • sex and two-year recidivism

[Lin Zhu, Yijun Bian and Lei You, AISTATS 2026](https://proceedings.mlr.press/v300/zhu26b.html) · [Authors' repository](https://github.com/ZhuMuMu0216/FairSHAP/tree/d070e24d7295d31444f64d84f932c5ece5e3456a)

**Question** — How much does modifying training features change accuracy, sensitivity to sex and group gaps in predictions of two-year recidivism?

## Results

[Read the results and comparison with Table 1](runs/compas-sex-20261228T183733008571Z/README.md) · [CSV](runs/compas-sex-20261228T183733008571Z/comparison.csv) · [Training log](runs/compas-sex-20261228T183733008571Z/training.log) · [All saved runs](runs/)

![Baseline and FairSHAP compared with the published means](runs/compas-sex-20261228T183733008571Z/comparison.png)

## Reproduce this run

1. Open [FairSHAP.ipynb](FairSHAP.ipynb) in Google Colab with a fresh Python CPU runtime, or use local Jupyter with Git and the [recorded packages](runs/compas-sex-20261228T183733008571Z/requirements.txt).
2. Choose **Runtime → Run all**. The notebook checks the pinned authors’ code revision and dataset digest before running five matched folds under both scaling protocols.
3. Check the reported means and log. The last code cell exports a ZIP. Download the executed notebook separately using **File → Download → Download .ipynb**.

The primary run follows the authors’ full-data scaling. The supplemental check refits the entire procedure using training-fold scaling. Only aggregate results are included.
