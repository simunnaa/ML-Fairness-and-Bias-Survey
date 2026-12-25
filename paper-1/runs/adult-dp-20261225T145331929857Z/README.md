# FairRR • Adult Census • demographic parity

Team 21 · Paper 1 · P12 · Google Colab · adult-dp-20261225T145331929857Z

## What changed

Across 100 matched splits, the mean test demographic parity gap (DDP) changed from **0.188215** to **0.006856**. The gap was smaller in 100 splits. Accuracy changed by **-2.079 percentage points** and positive-class F1 changed by **-0.086379** on a 0–1 scale.

![Test means and standard deviations compared with published values](comparison.png)

## Published and measured results

[Table 1, Adult row, panels A and B](https://proceedings.mlr.press/v238/john-ward24a/john-ward24a.pdf#page=6) · All values use the 0–1 scale. The primary run follows the released scaling procedure. SD is the sample standard deviation across splits. Difference is the measured mean minus the printed mean.

| Method | Metric | Paper ± SD | Primary run ± SD | Difference | Train-only scaling mean |
| --- | --- | ---: | ---: | ---: | ---: |
| Baseline | ACCURACY | 0.841 ± 0.003 | 0.840613 ± 0.003409 | -0.000387 | 0.840650 |
| Baseline | F1 | 0.620 ± 0.007 | 0.620029 ± 0.007153 | +0.000029 | 0.620754 |
| Baseline | DDP | 0.188 ± 0.006 | 0.188215 ± 0.005785 | +0.000215 | 0.189051 |
| FairRR | ACCURACY | 0.820 ± 0.004 | 0.819827 ± 0.003612 | -0.000173 | 0.819821 |
| FairRR | F1 | 0.534 ± 0.009 | 0.533650 ± 0.008697 | -0.000350 | 0.534194 |
| FairRR | DDP | 0.007 ± 0.005 | 0.006856 ± 0.005344 | -0.000144 | 0.006831 |

## How to interpret the differences

All six means round to the published values. The observed differences are within the precision of the printed table. This does not establish identical predictions.

The authors' helper standardizes test features using the test batch itself. This uses information about the held-out feature distribution. The last column uses only training means and standard deviations, with the same fitted models. This changed a mean by at most 0.000836 across the six entries. That sensitivity check measures the effect of scaling in this run. It cannot identify the cause of a difference from the paper.

The published results use scikit-learn defaults. This run used scikit-learn 1.6.1 on x86_64. The released requirements do not pin a solver version. There were 2300 fits with warnings out of 2,300. Repeated splits reuse observations, so their SD describes variability across these partitions.

DDP is the absolute difference between the groups' positive prediction rates. A smaller DDP does not establish equal error rates or individual fairness. FairRR targets zero disparity on training predictions. The held-out gap can remain positive.

## Reproducibility

- The [AdultCensus file at the recorded revision](https://github.com/UCLA-Trustworthy-AI-Lab/FairRR/blob/b827bc3442febe01db878204d5aa12f7f0366374/Datasets/AdultCensus) contains 48,842 rows. All were used. Label 1 means annual income above USD 50,000. The recorded binary sex attribute is represented by Sensitive 0 and 1.
- Seeds 0–99 define random 80/20 splits without stratification. Each split contains 39,073 training and 9,769 test rows. Both methods use the same split. The 12 predictors include Sensitive. The saved index, neighbour, weight and target are excluded.
- Both models use scikit-learn logistic regression with its defaults. The baseline keeps the original labels. FairRR shuffles each training stratum once and flips an integer count of labels at each candidate value of t. The search uses signed training disparity, zero target and an interval tolerance of 0.0001. Test labels stay unchanged.
- This independent Python implementation follows [algorithm.py](https://github.com/UCLA-Trustworthy-AI-Lab/FairRR/blob/b827bc3442febe01db878204d5aa12f7f0366374/algorithm.py) and [Myfunctions.py](https://github.com/UCLA-Trustworthy-AI-Lab/FairRR/blob/b827bc3442febe01db878204d5aa12f7f0366374/Myfunctions.py). Scaling and permutations are cached. The last fitted model is reused for testing. The trace records the t actually evaluated at each step.
- The comparison covers the Adult row in Table 1 for original training and FairRR with demographic parity. This isolates the survey's selected claim. Other datasets, objectives and methods are outside the experiment.

## Evidence

- [Training log](training.log) and [per-fit search trace](search_trace.csv). Step 0 is the baseline. Flip subscripts give the original Sensitive and Label pair.
- [Per-seed test scores and group rates](per_seed.csv), [paired differences](fairrr_minus_baseline.csv) and [comparison](comparison.csv).
- [Settings and dataset digest](settings.json) and [package versions](requirements.txt).
