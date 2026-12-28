#!/usr/bin/env python3
"""Cubes on the ratio variables z_r (r = a/b reduced): all 2^k sign patterns of the k ratios
with the smallest (b, a). Usage: cubes_z.py base.cnf zmap k prefix"""
import sys, itertools
base, zmap, k, pre = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
Z = sorted((int(b), int(a), int(v)) for _, a, b, v in (l.split() for l in open(zmap)))
vs = [v for b, a, v in Z[:k]]
lines = open(base).read().splitlines(); h = lines[0].split(); nv, nc = int(h[2]), int(h[3])
body = "\n".join(lines[1:]) + "\n"
for i, bits in enumerate(itertools.product([1, 0], repeat=k)):
    with open(f"{pre}_{i}.cnf", "w") as f:
        f.write(f"p cnf {nv} {nc + k}\n"); f.write(body)
        for v, bt in zip(vs, bits): f.write(f"{v if bt else -v} 0\n")
print("split on", [(a, b) for b, a, v in Z[:k]])
