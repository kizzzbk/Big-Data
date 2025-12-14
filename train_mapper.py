#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split(',')
    if len(parts) != 5:
        continue

    # 4 features + label
    features = list(map(float, parts[:4]))
    label = parts[4]

    print("__________________TRAIN MAPPER __________________:")
    # count class
    print(f"COUNT\t{label}\t1")

    # sum and sumsq for each feature
    for i, x in enumerate(features):
        print(f"SUM\t{label}\t{i}\t{x}")
        print(f"SUMSQ\t{label}\t{i}\t{x*x}")
