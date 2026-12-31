"""Recompute the paired comparisons in G1 from Team 21's archived runs.

Run with Python 3.9+ from the repository. No packages, downloads or model fits.
A cut-off here is a descriptive example, not a standard for fairness.
"""
from collections import Counter
from csv import DictReader
from math import isfinite
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
FAIRRR = "paper-1/runs/adult-dp-20261225T145331929857Z/per_seed.csv"
FAIRSHAP = "paper-2/runs/compas-sex-20261228T183733008571Z/per_fold.csv"
CUTS = (0.005, 0.010, 0.015, 0.020)

def load_pairs(filename, unit, expected, protocols, method, metrics):
    data = {}
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as source:
        for row in DictReader(source):
            key = (int(row[unit]), row["scaling"], row["method"])
            if key in data:
                raise ValueError(f"Duplicate row in {filename}: {key}")
            values = {m: float(row[m]) for m in metrics}
            if not all(isfinite(v) and 0 <= v <= 1 for v in values.values()):
                raise ValueError(f"Invalid score in {filename}: {key}")
            data[key] = values
    required = {(i, s, m) for i in expected for s in protocols for m in ("Baseline", method)}
    if data.keys() != required:
        raise ValueError(f"Missing or unexpected records: {data.keys() ^ required}")
    return data

def fairrr():
    protocols = ("authors", "train_only")
    seeds = range(100)
    data = load_pairs(FAIRRR, "seed", seeds, protocols, "FairRR", ["ddp"])
    result = []
    for limit in CUTS:
        # Each pair is ordered as (test-batch scaling, training-only scaling).
        flags = {i: tuple(data[i, s, "FairRR"]["ddp"] > limit for s in protocols)
                 for i in seeds}
        counts = Counter(flags.values())
        result.append((limit, counts[False, False], counts[True, False],
                       counts[False, True], counts[True, True],
                       [i for i in seeds if flags[i][0] != flags[i][1]]))
    return result

def fairshap():
    protocols = ("primary", "train_only")
    folds = range(1, 6)
    metrics = ("DR", "DP", "EO", "PQP")
    data = load_pairs(FAIRSHAP, "fold", folds, protocols, "FairSHAP", metrics)
    result = []
    for m in metrics:
        # Negative means the gap or risk is smaller after mitigation.
        changes = [[data[f, s, "FairSHAP"][m] - data[f, s, "Baseline"][m]
                    for f in folds] for s in protocols]
        flips = [i for i, (x, y) in enumerate(zip(*changes), 1) if x * y < 0]
        result.append((m, mean(changes[0]), mean(changes[1]), flips))
    return result

if __name__ == "__main__":
    print("Adult / FairRR / 100 paired splits")
    print("Gap > limit | neither | batch only | train only | both | disagree | affected seeds")
    for cut, neither, batch, train, both, changed in fairrr():
        print(f"{cut:.3f} | {neither} | {batch} | {train} | {both} | {len(changed)} | {changed}")
    print()
    print("COMPAS / FairSHAP / 5 paired folds")
    print("Metric | mean change (primary) | mean change (train only) | opposite-sign folds")
    for metric, primary, train, flips in fairshap():
        print(f"{metric} | {primary:+.6f} | {train:+.6f} | {flips}")
