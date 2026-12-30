# BanStereoSet: A Dataset to Measure Stereotypical Social Biases in LLMs for Bangla

AI-assisted reading draft. Student review and personal annotations are pending.

Source: https://aclanthology.org/2025.findings-acl.179/
DOI: 10.18653/v1/2025.findings-acl.179

A culturally adapted Bangla benchmark tests whether LLMs choose stereotypical completions. Read this first: the task and language context are familiar, and the main paper is short. It measures bias; it does not introduce a debiasing algorithm.

## Page-linked notes

### 01. SCOPE - original PDF page 1
The benchmark contains 1,194 items across nine bias categories. Treat this as a dataset for measuring stereotypical choices, not a method that removes bias.

### 02. METHOD - original PDF page 2
GPT-4-assisted translation was checked by four bilingual native speakers. Human review improves quality, but translation and cultural adaptation can still affect the comparison.

### 03. DESIGN - original PDF page 2
Bangla does not preserve English he/she distinctions directly. Added gender phrases make the attribute explicit. Reader task: explain how this changes the stimulus.

### 04. DATA - original PDF page 3
Regional bias has only 63 items, versus 241 for race. Category averages have different uncertainty; avoid treating all percentages as equally precise.

### 05. CONTROL - original PDF page 3
Four LLMs and three prompt templates are evaluated. The reported main results average across templates; a single prompt run is not an exact reproduction.

### 06. RESULT - original PDF page 4
Table 2, Region: GPT-4o is 82.14% for Bangla and 11.53% for English. These are stereotypical-response percentages after unrelated answers are excluded, not accuracy scores.

### 07. METRIC - original PDF page 4
Conceptually, the score is 100*S/(S+A), where S and A are stereotypical and anti-stereotypical choices. Check unrelated-answer rates too: a low bias score alone cannot establish language competence.

### 08. INTERPRETATION - original PDF page 4
The target is nuanced: balanced choices are generally preferred, but the authors prefer lower stereotype rates for StereoSet-derived categories with severely negative associations. Do not claim zero is always best.

### 09. LIMITATION - original PDF page 5
Small categories and explicit multiple-choice prompts limit coverage. A result on this benchmark does not prove fair behavior in real conversations.

### 10. READER QUESTION - original PDF page 5
Proposed follow-up, not a proven novel gap: do model rankings change when both relevance rate and stereotype rate are reported, using the same items across prompt paraphrases? Check prior work before claiming novelty.

## Questions for your own reading

- Why are unrelated answers excluded, and what information does that exclusion hide?
- Why is 50% not the desired target in every category?
- Does the region result imply Bangla is always more biased than English? Explain why not.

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