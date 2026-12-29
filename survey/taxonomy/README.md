# Fairness and bias in machine learning

Team 21 grouped 30 papers published from 2023 to 2026 by their main research question. Each paper appears in one of seven categories. The IDs and category names match the [survey index](../papers.csv).

![A tree grouping 13 studies on bias assessment, 11 on data and training, and 6 on predictions and decisions. The full list follows below.](taxonomy.png)

[Linked PDF with full titles](taxonomy.pdf) · [Editable diagram](taxonomy.svg) · [Editable paper index](paper-index.svg)

## How the categories work

**Bias assessment** covers studies that measure differences across groups or investigate their causes. **Data and training** covers studies that change the inputs, the learned representation or the training procedure. **Predictions and decisions** covers studies that adjust outputs or design the rule for a final decision.

For papers that span more than one stage, the primary contribution determines placement. For example, FairCrowd adjusts the consensus after people vote. FedFACT supports calibration during and after training, and the survey focuses on its training procedure.

Both reproductions fall under preprocessing. [FairRR](../../paper-1/README.md) changes training labels, while [FairSHAP](../../paper-2/README.md) changes selected feature values.

## Paper index

### Bias assessment (13 papers)

#### Bias measurement

- **P03** · [Benchmarking Bengali Dialectal Bias: A Multi-Stage Framework Integrating RAG-Based Translation and Human-Augmented RLAIF](https://aclanthology.org/2026.emnlp-main.9/) (2026)
- **P10** · [BharatBBQ: A Multilingual Bias Benchmark for Question Answering in the Indian Context](https://aclanthology.org/2025.tacl-1.75/) (2025)
- **P11** · [Social Bias Evaluation for Large Language Models Requires Prompt Variations](https://aclanthology.org/2025.findings-emnlp.783/) (2025)
- **P13** · [ABCFair: an Adaptable Benchmark approach for Comparing Fairness Methods](https://proceedings.neurips.cc/paper_files/paper/2024/hash/46bae562da84d63269673808e8eff777-Abstract-Datasets_and_Benchmarks_Track.html) (2024)
- **P18** · [A Multilingual Social Bias Benchmark Incorporating Thinking Processes](https://aclanthology.org/2026.acl-long.2204/) (2026)
- **P19** · [Beyond Names: How Grammatical Gender Markers Bias LLM-based Educational Recommendations](https://aclanthology.org/2026.eacl-long.264/) (2026)
- **P21** · [Size-adaptive Hypothesis Testing for Fairness](https://papers.nips.cc/paper_files/paper/2025/hash/8cdc8e07038dcd423d382048b7063d07-Abstract-Conference.html) (2025)
- **P24** · [BanStereoSet: A Dataset to Measure Stereotypical Social Biases in LLMs for Bangla](https://aclanthology.org/2025.findings-acl.179/) (2025)
- **P25** · [Multilingual Text-to-Image Generation Magnifies Gender Stereotypes](https://aclanthology.org/2025.acl-long.966/) (2025)
- **P27** · [Evaluating the Fairness of Deep Learning Uncertainty Estimates in Medical Image Analysis](https://proceedings.mlr.press/v227/mehta24a.html) (2024)

#### Causal auditing

- **P05** · [PopResume: Causal Fairness Evaluation of LLM/VLM Resume Screeners with Population-Representative Dataset](https://aclanthology.org/2026.emnlp-main.2/) (2026)
- **P14** · [Do Counterfactually Fair Image Classifiers Satisfy Group Fairness? – A Theoretical and Empirical Study](https://proceedings.neurips.cc/paper_files/paper/2024/hash/65b4660c1fee9842472e1557b582c940-Abstract-Datasets_and_Benchmarks_Track.html) (2024)
- **P29** · [The Fragility of Fairness: Causal Sensitivity Analysis for Fair Machine Learning](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f7be3ebca4980b59fe3f665011115395-Abstract-Datasets_and_Benchmarks_Track.html) (2024)

### Data and training (11 papers)

#### Preprocessing

- **P12** · [FairRR: Pre-Processing for Group Fairness through Randomized Response](https://proceedings.mlr.press/v238/john-ward24a.html) (2024)
- **P16** · [FairSHAP: Preprocessing for Fairness Through Attribution-Based Data Augmentation](https://proceedings.mlr.press/v300/zhu26b.html) (2026)

#### Representation learning

- **P04** · [Measuring Mechanistic Independence: Can Bias Be Removed Without Erasing Demographics?](https://aclanthology.org/2026.eacl-long.199/) (2026)
- **P09** · [Fairness-aware Anomaly Detection via Fair Projection](https://proceedings.neurips.cc/paper_files/paper/2025/hash/23a8fdc2952481a626e2f9953c985d56-Abstract-Conference.html) (2025)
- **P22** · [On Optimal Steering to Achieve Exact Fairness](https://proceedings.neurips.cc/paper_files/paper/2025/hash/090773124d680c312e0d2447d72f8981-Abstract-Conference.html) (2025)

#### In-processing

- **P06** · [Subgroups Matter for Robust Bias Mitigation](https://proceedings.mlr.press/v267/alloula25a.html) (2025)
- **P07** · [FedFACT: A Provable Framework for Controllable Group-Fairness Calibration in Federated Learning](https://proceedings.neurips.cc/paper_files/paper/2025/hash/17ca2b635fdb94dbd3292da790e3fd46-Abstract-Conference.html) (2025)
- **P08** · [Some Optimizers are More Equal: Understanding the Role of Optimizers in Group Fairness](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1395b425d06a50e42fafe91cf04f3a98-Abstract-Conference.html) (2025)
- **P17** · [Equalized Generative Treatment: Matching f-divergences for Fairness in Generative Models](https://proceedings.mlr.press/v306/verine26a.html) (2026)
- **P20** · [On Group Sufficiency Under Label Bias](https://papers.nips.cc/paper_files/paper/2025/hash/b78adc1c1558bf344809275854d40fd6-Abstract-Conference.html) (2025)
- **P30** · [Searching for Fairer Machine Learning Ensembles](https://proceedings.mlr.press/v224/feffer23a.html) (2023)

### Predictions and decisions (6 papers)

#### Post-processing

- **P01** · [Optimal Fair Aggregation of Crowdsourced Noisy Labels using Demographic Parity Constraints](https://proceedings.mlr.press/v306/singer26a.html) (2026)
- **P02** · [Fair Decisions from Calibrated Scores: Achieving Optimal Classification While Satisfying Sufficiency](https://proceedings.mlr.press/v306/benger26a.html) (2026)
- **P15** · [Fair and Optimal Classification via Post-Processing](https://proceedings.mlr.press/v202/xian23b.html) (2023)
- **P26** · [BiasFilter: An Inference-Time Debiasing Framework for Large Language Models](https://aclanthology.org/2025.findings-emnlp.821/) (2025)
- **P28** · [OxonFair: A Flexible Toolkit for Algorithmic Fairness](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ab6022d3d669b5baafa24c91d7c407a6-Abstract-Conference.html) (2024)

#### Decision rules

- **P23** · [Individual Fairness In Strategic Classification](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ce982f32f045d35df99d9b38f80be026-Abstract-Conference.html) (2025)

