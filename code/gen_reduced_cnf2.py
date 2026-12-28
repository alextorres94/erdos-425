#!/usr/bin/env python3
"""CNF (v2, compact) for the reduced model of F(N) >= K (see model.py for the block lemma).
Variables: y_c (core c), w_T (pattern T), g_{T,i} copies (i=1..|T|-2) with g <-> w_T,
then a sequential counter: (#y true) + sum_T (|T|-1) w_T >= K - (#big primes).
Hall constraints #{T chosen : max T >= t} <= cap_t are also sequential counters (at-most)."""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from model import *
from collections import defaultdict
N, K = int(sys.argv[1]), int(sys.argv[2])
M = build(N)
nv = 0
def new():
    global nv; nv += 1; return nv
cl = []
y = {c: new() for c in M['U']}
w = {T: new() for T in M['pats']}
for q in M['quads']: cl.append([-y[c] for c in q])
byr = defaultdict(list)
for T in M['pats']:
    for r in Q(T): byr[r].append(w[T])
# z_r: "some chosen pattern has ratio r" (only w_T -> z_r is needed: setting z_r to the
# OR of its w_T satisfies every clause below whenever the patterns and core are compatible)
z = {}
for r in sorted(byr):
    z[r] = new()
    if len(sys.argv) > 3: print('z', r[0], r[1], z[r], file=sys.stderr)
    for v in byr[r]: cl.append([-v, z[r]])
pending_amo = [byr[r] for r in sorted(byr) if len(byr[r]) > 1]
for a, b in combinations(M['U'], 2):
    r = ratio(a, b)
    if r in z: cl.append([-y[a], -y[b], -z[r]])
def atleast(lits, k):  # sequential counter, asserts sum(lits) >= k
    if k <= 0: return
    if k > len(lits): cl.append([]); return
    S = {}
    def s(i, j):
        if j == 0: return True
        if j > i: return False
        return S[i, j]
    for i in range(1, len(lits) + 1):
        for j in range(1, min(i, k) + 1):
            S[i, j] = new()
            v = S[i, j]; a = s(i - 1, j); b = s(i - 1, j - 1)
            if a is not True: cl.append([-v, lits[i - 1]] + ([a] if a is not False else []))
            if a is not True and b is not True: cl.append([-v] + [l for l in (a, b) if l is not False])
    cl.append([S[len(lits), k]])
def atmost(lits, k):  # sequential counter (Sinz), asserts sum(lits) <= k, size O(n k)
    n = len(lits)
    if k >= n: return
    if k == 0:
        for l in lits: cl.append([-l])
        return
    # R[i][j] is implied by "at least j+1 of lits[0..i] are true", j = 0..k-1
    R = [[new() for j in range(k)] for i in range(n)]
    for i in range(n):
        x = lits[i]
        cl.append([-x, R[i][0]])
        if i > 0:
            for j in range(k):
                cl.append([-R[i - 1][j], R[i][j]])
                if j + 1 < k: cl.append([-x, -R[i - 1][j], R[i][j + 1]])
            cl.append([-x, -R[i - 1][k - 1]])  # k already among lits[0..i-1], so x_i must be false
for L in pending_amo: atmost(L, 1)
for t in range(2, M['mmax'] + 1):
    L = [w[T] for T in M['pats'] if max(T) >= t]
    if len(L) > M['cap'][t]: atmost(L, M['cap'][t])
units = list(y.values())
for T in M['pats']:
    units.append(w[T])
    for i in range(len(T) - 2):
        g = new(); cl.append([-g, w[T]]); cl.append([g, -w[T]]); units.append(g)
atleast(units, K - len(M['big']))
print(f"p cnf {nv} {len(cl)}")
for c in cl: print(" ".join(map(str, c)), 0)
