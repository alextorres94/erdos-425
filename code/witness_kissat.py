#!/usr/bin/env python3
"""Lower-bound witnesses: solve the reduced CNF at K = F(N) with kissat, decode core C and
patterns, and rebuild the full set A (patterns to the blocks with largest N//p first).
Usage: witness_kissat.py values.txt N0 N1 > witnesses.txt"""
import sys, subprocess, os, tempfile
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from model import build
from witness_from_cpsat import full_set
vals = dict(tuple(map(int, l.split()[:2])) for l in open(sys.argv[1]))
KIS = os.path.join(D, '..', 'tools', 'kissat', 'build', 'kissat')
for N in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
    K = vals[N]; M = build(N)
    with tempfile.NamedTemporaryFile('w', suffix='.cnf', delete=False) as f:
        subprocess.run(['python3', os.path.join(D, 'gen_reduced_cnf.py'), str(N), str(K)], stdout=f, check=True)
    out = subprocess.run([KIS, '-q', '--sat', f.name], capture_output=True, text=True).stdout
    os.unlink(f.name)
    assert 's SATISFIABLE' in out, N
    true = {int(x) for l in out.splitlines() if l.startswith('v') for x in l.split()[1:] if int(x) > 0}
    nU = len(M['U'])
    C = [c for i, c in enumerate(M['U']) if i + 1 in true]
    Ts = [T for j, T in enumerate(M['pats']) if nU + j + 1 in true]
    A = full_set(N, C, Ts, M)
    assert len(A) >= K, (N, len(A), K)
    print(N, len(A), *A, flush=True)
