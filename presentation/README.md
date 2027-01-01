# Fairness and Bias in Machine Learning

**Team 21** · Shakibul Islam Munna (2022831013) and Adnan Sami Asif (2022831002)

[View the 15 slides (PDF)](Team21-ML-Fairness.pdf) · [Download the editable PowerPoint](Team21-ML-Fairness.pptx)

We reviewed 30 studies from 2023 to 2026 and reproduced selected results from two papers. Both methods improved the fairness measure we tested, with a drop in accuracy.

- **FairRR on Adult Income** reduced the average gap in positive prediction rates between the two gender groups from 18.82 to 0.69 percentage points. Accuracy fell from 84.06% to 81.98%.
- **FairSHAP on COMPAS** reduced average discriminative risk from 0.0883 to 0.0641. Accuracy fell by 1.26 percentage points. The direction of the changes in the recall and precision gaps depended on how we scaled the inputs.

The two experiments use different datasets and fairness measures. We compare each method with its own baseline.

## Seven-minute presentation

The PowerPoint includes Banglish speaking cues, timing and references. The PDF shows the audience view. Munna presents slides 1–9 and hands over to Adnan at 3:25. The talk ends at 6:45, leaving 15 seconds for transitions. Both speakers take questions for three minutes.

| Slide | Time | Speaker | Topic |
| ---: | --- | --- | --- |
| 1 | 0:00–0:15 | Munna | Fairness and Bias in Machine Learning |
| 2 | 0:15–0:40 | Munna | What changed with FairRR on Adult Income? |
| 3 | 0:40–1:00 | Munna | Where do researchers look for bias? |
| 4 | 1:00–1:15 | Munna | What the other 23 studies add |
| 5 | 1:15–1:35 | Munna | What counts as a positive prediction? |
| 6 | 1:35–2:00 | Munna | How seven studies measured fairness |
| 7 | 2:00–2:25 | Munna | How researchers changed the fairness test |
| 8 | 2:25–2:55 | Munna | FairRR brought the two prediction rates closer |
| 9 | 2:55–3:25 | Munna | FairRR narrowed the gap in all 100 splits |
| 10 | 3:25–4:05 | Adnan | How sensitive is the model to the gender code? |
| 11 | 4:05–4:45 | Adnan | FairSHAP reduced sensitivity in all five folds |
| 12 | 4:45–5:20 | Adnan | Two group gaps changed direction |
| 13 | 5:20–5:55 | Adnan | The same flag count hid 10 disagreements |
| 14 | 5:55–6:25 | Adnan | Which improvements hold up on new data? |
| 15 | 6:25–6:45 | Adnan | Smaller gaps came with lower accuracy |

## Survey evidence

| Slides | Supporting material |
| --- | --- |
| 1–4 | [Paper index](../survey/papers.csv), [taxonomy diagram](../survey/taxonomy/taxonomy.pdf) and [classification criteria](../survey/taxonomy/README.md) |
| 5 | [Datasets and evaluation metrics](../survey/datasets-and-evaluation/README.md) |
| 4, 6–7 | [Comparison of all 30 papers](../survey/comparative-analysis/README.md) and [published results with source locations](../survey/comparative-analysis/comparison.csv) |
| 12–13 | [Checks for scaling and split stability](../survey/research-gaps/check_stability.py) |
| 14–15 | [Research gaps and future directions](../survey/research-gaps/README.md) and [paper mapping](../survey/research-gaps/paper-gap-map.csv) for questions G1, G5 and G8 |

## Reproduction evidence

### P12 · FairRR on Adult Income

We implemented FairRR in Python and compared logistic regression before and after changing selected training labels. Slide 8 shows one test split (seed 0). Slides 2 and 9 report averages over 100 matched 80/20 splits. The published figures come from the Adult row of Table 1.

On slide 13, each scaling rule flagged 57 splits where the gap exceeded 0.005. The two rules agreed on 52 flagged splits and differed on 10. We chose this cutoff after looking at the runs, and the splits overlap. This check illustrates how the choice of scaling rule can change a verdict.

[Paper and setup](../paper-1/README.md) · [Notebook](../paper-1/FairRR.ipynb) · [Comparison](../paper-1/runs/adult-dp-20261225T145331929857Z/comparison.csv) · [Per-split rates](../paper-1/runs/adult-dp-20261225T145331929857Z/per_seed.csv) · [Training log](../paper-1/runs/adult-dp-20261225T145331929857Z/training.log)

### P16 · FairSHAP on COMPAS

We ran the authors’ code with XGBoost on five matched folds. Slides 10 and 11 compare changes in predicted probability when we switched the gender code in a test record and kept its other inputs fixed. The published figures come from the COMPAS rows of Table 1.

For slide 12, we repeated matching, feature attribution and model fitting using training records alone to set the scale. The recall and precision gaps changed direction. The experiment cannot isolate which step caused that change.

[Paper and setup](../paper-2/README.md) · [Notebook](../paper-2/FairSHAP.ipynb) · [Comparison](../paper-2/runs/compas-sex-20261228T183733008571Z/comparison.csv) · [Per-fold scores](../paper-2/runs/compas-sex-20261228T183733008571Z/per_fold.csv) · [Training log](../paper-2/runs/compas-sex-20261228T183733008571Z/training.log)
