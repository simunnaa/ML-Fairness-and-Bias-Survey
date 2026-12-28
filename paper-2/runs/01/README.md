# Run 01 · Partial, excluded from comparison

The first three folds completed and passed the independent metric checks. When a worker was reused, it resolved relative paths from its previous output directory and raised FileNotFoundError before training folds 4 and 5. We retained the three original logs and histories here. The [runner diff](runner.diff) describes this earlier version relative to the corrected script. Its normalized source checksum matches [settings](settings.json).

Run 02 passes resolved paths directly to workers and repeats all five folds from scratch. Only run 02 contributes to the reported results.
