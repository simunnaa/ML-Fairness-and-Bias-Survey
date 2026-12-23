# Reproduction 1

## Target

- Paper ID, title and DOI or working link
- Original table, row, metric definition and exact value
- Authors' code link and revision, or details of your own implementation
- Dataset source, version, download steps, split and preprocessing
- Sensitive attribute, comparison groups and positive outcome

## How to run

Document the environment, package versions, random seed, model settings and exact command or notebook cell order. Save your actual code beside this file. Put local raw data in `data/`, which Git ignores.

## Evidence for each run

Create a new directory such as `runs/01/`. Keep earlier runs. Save the true training output, settings, evaluation results and a short note connecting this run to the code version. Keep only aggregate metrics in shared logs. Review all files for private data before pushing.

**Local Python example** — From this paper folder, adapt the filename and arguments to your actual training script. Use a new run number each time.

```bash
mkdir -p runs/01
python3 -u train.py 2>&1 | tee runs/01/training.log
```

This captures what the script prints. Make sure the script actually reports the relevant training progress, settings and evaluation. If a model fits in a single step, record fit start, completion, sample counts and resulting metrics.

**Colab** — Save an executed notebook with outputs. Download the notebook and any generated log and metrics files before closing the session. Copy them into this project and push them. For a text-only training cell, you can place `%%capture training` on the first line of the cell and run the following in the next cell.

```python
from pathlib import Path
Path("training.log").write_text(training.stdout + "\n" + training.stderr, encoding="utf-8")
training.show()
```

Inspect the saved log. If your library reports progress elsewhere, export its native training history too.

## Comparison

| Run | Metric and unit | Published | Reproduced | Difference | Explanation and log link |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Use the same scale and group definitions as the paper. State any changed data subset, split, seed, preprocessing, model or hardware constraints. Distinguish observed differences from possible causes.
