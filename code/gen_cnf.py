#!/usr/bin/env python3
"""CNF for: there is A in {1..N}, |A| >= K, with all products a*b (a<b in A) distinct.
Variables 1..N: x_n = [n in A].  Product clauses: for every two distinct pairs
a<b, c<d with a*b = c*d (all four numbers are then distinct), the clause
(-a -b -c -d).  Cardinality: sequential counter for sum x_n >= K.
Usage: gen_cnf.py N K > file.cnf"""
import sys
from collections import defaultdict
N, K = int(sys.argv[1]), int(sys.argv[2])
prod = defaultdict(list)
for a in range(1, N + 1):
    for b in range(a + 1, N + 1):
        prod[a * b].append((a, b))
cl = []
for pairs in prod.values():
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            (a, b), (c, d) = pairs[i], pairs[j]
            cl.append([-a, -b, -c, -d])
# sequential counter: s(i,j) <-> "at least j of x_1..x_i are true", j = 1..K
nv = N
s = {}
for i in range(1, N + 1):
    for j in range(1, K + 1):
        if j <= i:
            nv += 1; s[i, j] = nv
def S(i, j):  # returns literal or True/False constant
    if j == 0: return True
    if j > i: return False
    return s[i, j]
for i in range(1, N + 1):
    for j in range(1, min(i, K) + 1):
        v = s[i, j]
        # s(i,j) -> s(i-1,j) or x_i
        a = S(i - 1, j)
        c1 = [-v, i] + ([a] if a is not False else [])
        if a is True: pass
        else: cl.append(c1)
        # s(i,j) -> s(i-1,j) or s(i-1,j-1)
        b = S(i - 1, j - 1)
        if a is True or b is True: pass
        else: cl.append([-v] + [l for l in (a, b) if l is not False])
cl.append([S(N, K)] if K <= N else [])
print(f"p cnf {nv} {len(cl)}")
for c in cl: print(" ".join(map(str, c)), 0)
