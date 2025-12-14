#!/usr/bin/env python3
import sys
from collections import defaultdict

# Lưu thống kê
count = defaultdict(int)              # COUNT[class]
sum_feat = defaultdict(float)         # SUM[class, i]
sumsq_feat = defaultdict(float)       # SUMSQ[class, i]

# -----------------------
# Read mapper output
# -----------------------
for line in sys.stdin:
    parts = line.strip().split('\t')
    if not parts:
        continue

    if parts[0] == "COUNT":
        _, label, v = parts
        count[label] += int(v)

    elif parts[0] == "SUM":
        _, label, idx, v = parts
        sum_feat[(label, int(idx))] += float(v)

    elif parts[0] == "SUMSQ":
        _, label, idx, v = parts
        sumsq_feat[(label, int(idx))] += float(v)

# -----------------------
# Output model
# -----------------------
print("__________________TRAIN REDUCER __________________:")
for label in count:
    print(f"COUNT\t{label}\t{count[label]}")

for (label, idx), s in sum_feat.items():
    mean = s / count[label]
    print(f"MEAN\t{label}\t{idx}\t{mean}")

for (label, idx), ss in sumsq_feat.items():
    mean = sum_feat[(label, idx)] / count[label]
    var = ss / count[label] - mean * mean
    if var <= 0:
        var = 1e-9   # tránh chia cho 0
    print(f"VAR\t{label}\t{idx}\t{var}")
