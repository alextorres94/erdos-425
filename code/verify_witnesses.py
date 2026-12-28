#!/usr/bin/env python3
"""Lower bounds: check from the definition that each listed set A is a subset of {1..N}
with all products a*b (a<b) distinct, and |A| equals the listed F(N).
Input lines: N F(N) a1 a2 ... (plain Python, no shared code)."""
import sys
bad = 0; cnt = 0
for line in open(sys.argv[1]):
    t = list(map(int, line.split()))
    if not t: continue
    N, F, A = t[0], t[1], t[2:]
    ok = len(A) == F and len(set(A)) == F and all(1 <= a <= N for a in A)
    prods = [A[i] * A[j] for i in range(len(A)) for j in range(i + 1, len(A))]
    ok = ok and len(prods) == len(set(prods))
    cnt += 1
    if not ok: bad += 1; print("FAIL", N)
print(cnt, "witnesses checked,", bad, "failures")
