# Run 02 · Complete five-fold run

The [runner](../../reproduce.py) at this commit called the FairSHAP revision recorded in [settings](settings.json). Source and data hashes normalize Windows line endings to LF. The [package lock](requirements.txt) lists the actual environment. From paper-2, the training command was `../../venv/Scripts/python -u reproduce.py ../../fair runs/02` with Python UTF-8 mode enabled. The comparison script was then rerun to include both SD conventions.

| Fold | Training and evaluation log | Aggregate history |
| --- | --- | --- |
| 1 | [Log](fold-1.log) | [CSV](saved_results/compas/2-4_fairSHAP-KernelExplainer-0.05_NN_1-fold_results.csv) |
| 2 | [Log](fold-2.log) | [CSV](saved_results/compas/2-4_fairSHAP-KernelExplainer-0.05_NN_2-fold_results.csv) |
| 3 | [Log](fold-3.log) | [CSV](saved_results/compas/2-4_fairSHAP-KernelExplainer-0.05_NN_3-fold_results.csv) |
| 4 | [Log](fold-4.log) | [CSV](saved_results/compas/2-4_fairSHAP-KernelExplainer-0.05_NN_4-fold_results.csv) |
| 5 | [Log](fold-5.log) | [CSV](saved_results/compas/2-4_fairSHAP-KernelExplainer-0.05_NN_5-fold_results.csv) |

Fit 1 is the baseline. Later fits correspond in order to the remaining history rows. The upstream log calls eligible feature positions “data points modified”. The action_number column gives the actual number of ranked feature positions selected at each step. No records or individual predictions are saved.

See the [fold endpoints](folds.csv), [comparison](comparison.csv), [chart](changes.png) and [interpretation](../../README.md). The aggregate histories contain fractions. The chart multiplies paired differences by 100.
