#!/usr/bin/env python3
"""Check data/cube_cert.log: every cube of every needed instance has a line with
[s UNSATISFIABLE] and [drat-trim s VERIFIED ...]. Usage: check_log.py needed.txt cube_cert.log"""
import sys, re
need = [tuple(map(int, l.split())) for l in open(sys.argv[1]) if l.strip()]
ok = {}
for l in open(sys.argv[2]):
    m = re.match(r'(\S+)\.cnf sha=(\w+) \[s UNSATISFIABLE\].*\[drat-trim s VERIFIED', l)
    if m: ok[m.group(1)] = m.group(2)
missing = []
for N, K in need:
    names = [f"N{N}_K{K}_full"] if N < 90 else [f"N{N}_K{K}_{i}" for i in range(256)]
    missing += [n for n in names if n not in ok]
print(len(need), "instances,", sum(1 if N < 90 else 256 for N, K in need), "proof jobs,", len(missing), "missing")
for n in missing: print(n)
