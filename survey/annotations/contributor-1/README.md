# Fairness and bias in machine learning

**Team 21 · Contributor 1 · Shakibul Islam Munna**  
[Survey index](../../papers.csv) · [Taxonomy](../../taxonomy/README.md) · [Comparative analysis](../../comparative-analysis/README.md)

These three studies ask where a fairness intervention can change a decision. FairCrowd adjusts the result of a vote, FairRR changes training labels, and Xian et al. adjust how a trained model’s scores become predictions.

## Annotated papers

| Paper | Question to follow | PDF pages with notes |
| --- | --- | --- |
| [P01 · FairCrowd](P01-FairCrowd/P01_FairCrowd_annotated.pdf) | Can a crowd agree on every label and still reproduce a group gap? | 2, 8, 9 |
| [P12 · FairRR](P12-FairRR/P12_FairRR_annotated.pdf) | What happens to accuracy and F1 when the gap in positive predictions shrinks? | 2, 6, 8 |
| [P15 · Fair Classification](P15-Fair-Classification/P15_Fair_Classification_annotated.pdf) | Can the same model scores lead to different decisions across groups? | 3, 8, 9 |

Open the PDF bookmarks to jump to each note. Page numbers count from the first page of each PDF.

## FairRR on Adult

In Table 1, the demographic parity gap fell from 0.188 to 0.007. Accuracy fell from 84.1% to 82.0%, and F1 fell from 0.620 to 0.534. The note on page 8 connects the zero target in Table 3 to a separate check of the [Team 21 experiment](../../../paper-1/README.md).

The [saved split results](../../../paper-1/runs/adult-dp-20261225T145331929857Z/per_seed.csv) show a mean gap of 0.006856. In 25 of the 100 test splits, the gap exceeded one percentage point. To check that count, filter for `method = FairRR` and `scaling = authors`, then count rows with `ddp > 0.01`.

## Original articles

- **P01** · Gabriel Singer, Samuel Gruffaz, Olivier Vo Van, Nicolas Vayatis, Argyris Kalogeratos. [Optimal Fair Aggregation of Crowdsourced Noisy Labels using Demographic Parity Constraints](https://proceedings.mlr.press/v306/singer26a.html). ICML 2026, *Proceedings of Machine Learning Research*, 306, pp. 113375-113404.
- **P12** · Joshua John Ward, Xianli Zeng, Guang Cheng. [FairRR: Pre-Processing for Group Fairness through Randomized Response](https://proceedings.mlr.press/v238/john-ward24a.html). AISTATS 2024, *Proceedings of Machine Learning Research*, 238, pp. 3826-3834.
- **P15** · Ruicheng Xian, Lang Yin, Han Zhao. [Fair and Optimal Classification via Post-Processing](https://proceedings.mlr.press/v202/xian23b.html). ICML 2023, *Proceedings of Machine Learning Research*, 202, pp. 37977-38012.

## Annotation and attribution

The highlights and margin notes were prepared with AI assistance. Each copy preserves the article text and page order, adds bookmarks and widens the margin on the three pages listed above. The original authors retain copyright. See the [PMLR publication agreement](https://proceedings.mlr.press/pmlr-license-agreement.html) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
