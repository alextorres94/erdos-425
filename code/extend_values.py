#!/usr/bin/env python3
"""Find F(N) for N0..N1 from F(N0-1) and its witness: F(N) is F(N-1) or F(N-1)+1.
Prime N: +1 (add N). Composite N: ask kissat whether the reduced CNF at K = F(N-1)+1 is SAT;
if so decode a witness, else the value stays. (No proofs here: the plateau ends are certified
separately.) Usage: extend_values.py witnesses.txt N0 N1 >> witnesses.txt"""
import sys, os, subprocess, tempfile
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from model import build, primes_upto
from witness_from_cpsat import full_set
KIS = os.path.join(D, '..', 'tools', 'kissat', 'build', 'kissat')
W = {}
for l in open(sys.argv[1]):
    t = list(map(int, l.split())); W[t[0]] = t[2:]
N0, N1 = int(sys.argv[2]), int(sys.argv[3]); P = set(primes_upto(N1)); prev = W[N0 - 1]
for N in range(N0, N1 + 1):
    if N in P: A = sorted(prev + [N])
    else:
        K = len(prev) + 1; M = build(N)
        with tempfile.NamedTemporaryFile('w', suffix='.cnf', delete=False) as f:
            subprocess.run(['python3', os.path.join(D, 'gen_reduced_cnf2.py'), str(N), str(K)], stdout=f, check=True)
        out = subprocess.run([KIS, '-q', f.name], capture_output=True, text=True).stdout; os.unlink(f.name)
        if 's SATISFIABLE' in out:
            true = {int(x) for l in out.splitlines() if l.startswith('v') for x in l.split()[1:] if int(x) > 0}
            nU = len(M['U'])
            C = [c for i, c in enumerate(M['U']) if i + 1 in true]
            Ts = [T for j, T in enumerate(M['pats']) if nU + j + 1 in true]
            A = full_set(N, C, Ts, M); assert len(A) >= K
        else:
            assert 's UNSATISFIABLE' in out; A = prev
    print(N, len(A), *A, flush=True); prev = A
