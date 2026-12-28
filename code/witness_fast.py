#!/usr/bin/env python3
"""Witnesses for N0..N1 given values: reuse the previous set when F(N) = F(N-1); add N when
N is prime and F(N) = F(N-1)+1 (a prime p > N/2 is in no product collision); otherwise
solve the reduced model with CP-SAT for that N. Usage: witness_fast.py values prev_witness_file N0 N1"""
import sys, os
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from solve_cpsat import solve
from witness_from_cpsat import full_set
from model import primes_upto
vals = dict(tuple(map(int, l.split()[:2])) for l in open(sys.argv[1]))
W = {}
for l in open(sys.argv[2]):
    t = list(map(int, l.split())); W[t[0]] = t[2:]
N0, N1 = int(sys.argv[3]), int(sys.argv[4])
P = set(primes_upto(N1))
prev = W[N0 - 1]
for N in range(N0, N1 + 1):
    F = vals[N]
    if F == len(prev): A = prev
    elif F == len(prev) + 1 and N in P: A = sorted(prev + [N])
    else:
        v, b, st, t, C, Ts, M = solve(N)
        assert v == F and st == 'OPTIMAL', (N, v, F, st)
        A = full_set(N, C, Ts, M)
    print(N, len(A), *A, flush=True); prev = A
