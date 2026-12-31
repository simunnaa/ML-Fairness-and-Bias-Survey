# Fairness and Bias in Machine Learning

**Team 21** · Shakibul Islam Munna (2022831013) and Adnan Sami Asif (2022831002)

[View the slides (PDF)](Team21-ML-Fairness.pdf) · [Download the editable PowerPoint](Team21-ML-Fairness.pptx)

We reviewed 30 studies from 2023–2026 and reproduced selected results from two preprocessing methods. FairRR narrowed the demographic parity gap on all 100 Adult splits while accuracy fell by 2.08 percentage points on average. On COMPAS, FairSHAP reduced sensitivity to the recorded sex field in all five folds. The direction of the recall and precision gap changes depended on which records we used for scaling.

## Seven-minute presentation

The PowerPoint contains speaker notes, timing cues and references for each slide. The PDF shows the audience view. Munna hands over to Adnan at 3:30. Both speakers take questions for three minutes after slide 10.

| Slide | Time | Speaker | Topic |
| ---: | --- | --- | --- |
| 1 | 0:00–0:20 | Shakibul Islam Munna | Opening question |
| 2 | 0:20–1:00 | Shakibul Islam Munna | Survey and taxonomy |
| 3 | 1:00–1:45 | Shakibul Islam Munna | Comparative analysis |
| 4 | 1:45–2:30 | Shakibul Islam Munna | Adult and demographic parity |
| 5 | 2:30–3:30 | Shakibul Islam Munna | FairRR results and handoff |
| 6 | 3:30–4:15 | Adnan Sami Asif | COMPAS and FairSHAP |
| 7 | 4:15–5:00 | Adnan Sami Asif | Published and reproduced results |
| 8 | 5:00–5:45 | Adnan Sami Asif | Scaling sensitivity |
| 9 | 5:45–6:20 | Adnan Sami Asif | Paired split check |
| 10 | 6:20–7:00 | Adnan Sami Asif | Future work and conclusion |

## Survey evidence

| Slides | Supporting material |
| --- | --- |
| 1–2 | [Paper index](../survey/papers.csv) and [taxonomy diagram](../survey/taxonomy/taxonomy.pdf) with [classification criteria](../survey/taxonomy/README.md) |
| 3 | [Comparison of all 30 papers](../survey/comparative-analysis/README.md) and [reported results with source locations](../survey/comparative-analysis/comparison.csv). The slide selects P15, P28, P24 and P03, one example per year. |
| 4–8 | [Datasets and evaluation metrics](../survey/datasets-and-evaluation/README.md) |
| 8–9 | [Reproducible checks of scaling and split stability](../survey/research-gaps/check_stability.py) |
| 10 | [Research gaps and future directions](../survey/research-gaps/README.md) and [paper mapping](../survey/research-gaps/paper-gap-map.csv). The three questions correspond to G1, G5 and G8. |

## Reproduction evidence

### P12 · FairRR on Adult

We implemented FairRR in Python and compared logistic regression with and without training label changes. Slide 4 shows seed 0. Slide 5 compares test means over 100 matched 80/20 splits with the Adult row of Table 1. The main run standardizes the test batch separately. Slide 9 compares this with scaling based on training statistics using the same fitted models. The 0.5 percentage point cutoff is an exploratory example chosen after reviewing the data. The splits overlap.

[Paper and setup](../paper-1/README.md) · [Notebook](../paper-1/FairRR.ipynb) · [Comparison](../paper-1/runs/adult-dp-20261225T145331929857Z/comparison.csv) · [Per-split rates](../paper-1/runs/adult-dp-20261225T145331929857Z/per_seed.csv) · [Training log](../paper-1/runs/adult-dp-20261225T145331929857Z/training.log)

### P16 · FairSHAP on COMPAS

We used the authors’ code with XGBoost and five matched folds. The survey index highlights the Adult example in Table 1. Our experiment uses the COMPAS rows grouped by sex in that same table. Slide 7 compares the published and measured means. On slide 8, a negative bar means the group gap narrowed relative to baseline. The training-only check repeats matching, attribution and fitting, so the cause of the discrepancy with the paper remains uncertain.

[Paper and setup](../paper-2/README.md) · [Notebook](../paper-2/FairSHAP.ipynb) · [Comparison](../paper-2/runs/compas-sex-20261228T183733008571Z/comparison.csv) · [Per-fold scores](../paper-2/runs/compas-sex-20261228T183733008571Z/per_fold.csv) · [Training log](../paper-2/runs/compas-sex-20261228T183733008571Z/training.log)

The slides use the archived [survey and experiment files at revision e367ffc](https://github.com/simunnaa/ML-Fairness-and-Bias-Survey/tree/e367ffc4c9cbca567278e3c1cf5fbec3bdbf08ab). The cover illustration was generated with OpenAI ImageGen.
