#!/usr/bin/env python3
import sys
import math

# -------------------------
# Load Gaussian NB model
# -------------------------
model = {}
classes = set()

with open("model.txt") as f:
    for line in f:
        parts = line.strip().split('\t')

        if parts[0] == "COUNT":
            _, label, count = parts
            model[(label, "COUNT")] = int(count)
            classes.add(label)

        elif parts[0] == "MEAN":
            _, label, idx, mean = parts
            model[(label, int(idx), "MEAN")] = float(mean)

        elif parts[0] == "VAR":
            _, label, idx, var = parts
            model[(label, int(idx), "VAR")] = float(var)

total_samples = sum(model[(c, "COUNT")] for c in classes)

# -------------------------
# Gaussian PDF (log)
# -------------------------
def log_gaussian(x, mean, var):
    if var == 0:
        return -1e9
    return -0.5 * math.log(2 * math.pi * var) - ((x - mean) ** 2) / (2 * var)

# -------------------------
# Prediction
# -------------------------
print("__________________PREDICT MAPPER __________________:")
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split(',')
    features = list(map(float, parts[:4]))

    scores = {}

    for c in classes:
        # prior
        prior = math.log(model[(c, "COUNT")] / total_samples)
        score = prior

        for i, x in enumerate(features):
            mean = model[(c, i, "MEAN")]
            var = model[(c, i, "VAR")]
            score += log_gaussian(x, mean, var)

        scores[c] = score

    best_class = max(scores, key=scores.get)
    print(f"{best_class}\t{line}")
