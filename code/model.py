"""Reduced model for F(N) (Erdős #425), based on the block lemma (see WRITEUP).
s = isqrt(N). Big primes p > s; block of p = {u p : u <= N//p}. Core U = s-smooth numbers <= N.
F(N) = (#big primes) + max |C| + sum_T (|T|-1) w_T  subject to
  C subset of U with distinct pair products;
  chosen patterns T subset [1..s], |T|>=2, distinct pair products;
  reduced ratios Q(.) of C and of the chosen patterns pairwise disjoint;
  Hall: #{chosen T : max T >= t} <= #{big p : N//p >= t} for t = 2..s."""
from math import gcd, isqrt
from itertools import combinations
from collections import defaultdict
def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b'\0\0'
    for i in range(2, isqrt(n) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]
def valid(X):
    seen = set()
    for a, b in combinations(sorted(X), 2):
        if a * b in seen: return False
        seen.add(a * b)
    return True
def ratio(a, b):  # a < b
    g = gcd(a, b); return (a // g, b // g)
def Q(X): return {ratio(a, b) for a, b in combinations(sorted(X), 2)}
def build(N):
    s = isqrt(N)
    P = primes_upto(N)
    big = [p for p in P if p > s]
    small = [p for p in P if p <= s]
    def smooth(n):
        for p in small:
            while n % p == 0: n //= p
        return n == 1
    U = [n for n in range(1, N + 1) if smooth(n)]
    mmax = max([N // p for p in big], default=0)
    pats = []
    for k in range(2, mmax + 1):
        for T in combinations(range(1, mmax + 1), k):
            if valid(T): pats.append(T)
    cap = {t: sum(1 for p in big if N // p >= t) for t in range(1, mmax + 1)}
    prods = defaultdict(list)
    for a, b in combinations(U, 2): prods[a * b].append((a, b))
    quads = [(x + y) for L in prods.values() for x, y in combinations(L, 2)]
    return dict(N=N, s=s, big=big, U=U, pats=pats, cap=cap, quads=quads, mmax=mmax)
