# Paper 1 · FairRR

Team 21 · P12 · Adult Census • demographic parity

[Joshua John Ward, Xianli Zeng and Guang Cheng, AISTATS 2024](https://proceedings.mlr.press/v238/john-ward24a.html) · [Authors' repository](https://github.com/UCLA-Trustworthy-AI-Lab/FairRR/tree/b827bc3442febe01db878204d5aa12f7f0366374)

**Question** — How much does changing training labels to target demographic parity affect accuracy, positive-class F1 and the gap between groups' positive prediction rates?

## Results

[Read the results and comparison with Table 1](runs/adult-dp-20261225T145331929857Z/README.md) · [CSV](runs/adult-dp-20261225T145331929857Z/comparison.csv) · [Training log](runs/adult-dp-20261225T145331929857Z/training.log) · [All saved runs](runs/)

![Baseline and FairRR compared with the published means](runs/adult-dp-20261225T145331929857Z/comparison.png)

## Reproduce this run

1. Open [FairRR.ipynb](FairRR.ipynb) in Google Colab with a Python CPU runtime.
2. Set N_SPLITS to 100 and choose **Runtime → Run all**. The notebook downloads the pinned AdultCensus data and checks its SHA-256 digest before fitting.
3. Inspect the reported means and the log. The last cell saves a ZIP with the comparison, per-split output and software versions. Save the executed notebook separately with **File → Download → Download .ipynb**.

The primary comparison follows the authors' separate test scaling. The supplemental check estimates scaling parameters solely from the training data. Only aggregate results are included.
