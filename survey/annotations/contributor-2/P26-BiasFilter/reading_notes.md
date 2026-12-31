# BiasFilter: An Inference-Time Debiasing Framework for Large Language Models

AI-assisted reading draft. Student review and personal annotations are pending.

Source: https://aclanthology.org/2025.findings-emnlp.821/
DOI: 10.18653/v1/2025.findings-emnlp.821

BiasFilter generates several partial responses, scores their fairness, keeps stronger candidates and continues. The core algorithm is easy to narrate, although reward-model training and DPO require more study. Read this third after the two measurement papers.

## Page-linked notes

### 01. IDEA - original PDF page 1
The intervention operates during generation: sample continuations, score them, retain promising candidates and continue. This changes decoding rather than the base model's parameters.

### 02. DATA - original PDF page 3
The preference dataset has 2,301 continuation pairs and 1,894 conversation pairs. GPT-4 scores are followed by filtering and human verification; preference labels still reflect the chosen rubric.

### 03. TRAINING - original PDF page 3
A separate reward model is trained using preference pairs. No base-model fine-tuning does NOT mean no training anywhere. For Q&A, distinguish the generator from the fairness scorer.

### 04. METHOD - original PDF page 4
Explain the loop: extend surviving prefixes with several candidates, score each extended prefix, retain the top N, repeat, and return the highest-reward final candidate.

### 05. SETTINGS - original PDF page 5
For CEB: maximum 512 tokens, scoring every 128, up to 8 candidates and beam width 4. FairMT uses different settings. A reduced experiment must document such changes.

### 07. EVALUATION - original PDF page 5
CEB Bias Score is judge-based. FairMT Bias Rate is a percentage, and Regard is a separate measure. Do not mix their units or assume the evaluator is unbiased.

### 06. RESULT - original PDF page 6
Table 1, Llama-3-8B, CEB gender continuation: Bias Score 15.8 to 9.3; Regard 0.39 to 0.41. These are reported results, not results produced by this annotation task.

### 08. COUNTEREXAMPLE - original PDF page 7
Quality does not improve in every cell: Mistral CEB-continuation perplexity rises from 6.03 to 8.50 (lower is better). Describe the overall trend without claiming universal improvement.

### 09. COST - original PDF page 9
Table 6 reports time increasing from 24.9 to 98.3, about 3.95x. Better bias scores have a latency cost; do not describe inference-time filtering as free.

### 10. LIMITATION - original PDF page 9
The paper acknowledges reward-model training cost, extra inference latency, limited architecture coverage, and no toxicity coverage in its dataset. Bias mitigation is not a universal safety guarantee.

### 11. READER QUESTION - original PDF page 9
Proposed follow-up: under a fixed token budget, compare this filtering with a best-of-N baseline and independent human ratings, including relevant-answer rates. This is a study idea; novelty has not been established.

## Questions for your own reading

- Which model stays unchanged, and which model still needs training?
- How do candidate count and scoring frequency affect cost?
- Why is a lower judge-based Bias Score insufficient evidence of fairness in every setting?

## Student completion checklist

- Read the source pages and verify every retained draft note.
- Add your own interpretation, disagreement, and questions.
- Confirm these three papers do not overlap with your partner's annotated papers.
- Do not describe proposed follow-ups as novel gaps without checking prior work.

## Attribution and changes

Original article: copyright 2025 Association for Computational Linguistics; CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/
https://aclanthology.org/faq/copyright/
Added cover, expanded margins, highlights and English notes; original article pages retained.