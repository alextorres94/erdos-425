import sys, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from model import *
from ortools.sat.python import cp_model
from collections import defaultdict
def solve(N, workers=4, tlim=None):
    M = build(N); m = cp_model.CpModel()
    y = {c: m.NewBoolVar(f'y{c}') for c in M['U']}
    w = {T: m.NewBoolVar(f'w{T}') for T in M['pats']}
    for q in M['quads']: m.Add(sum(y[c] for c in q) <= 3)
    byr = defaultdict(list)
    for T in M['pats']:
        for r in Q(T): byr[r].append(w[T])
    for r, L in byr.items(): m.Add(sum(L) <= 1)
    for a, b in combinations(M['U'], 2):
        r = ratio(a, b)
        if r in byr: m.Add(y[a] + y[b] + sum(byr[r]) <= 2)
    for t in range(2, M['mmax'] + 1):
        m.Add(sum(w[T] for T in M['pats'] if max(T) >= t) <= M['cap'][t])
    m.Maximize(sum(y.values()) + sum((len(T) - 1) * w[T] for T in M['pats']))
    sv = cp_model.CpSolver(); sv.parameters.num_workers = workers
    if tlim: sv.parameters.max_time_in_seconds = tlim
    t0 = time.time(); st = sv.Solve(m)
    val = round(sv.ObjectiveValue()) + len(M['big']); bnd = round(sv.BestObjectiveBound()) + len(M['big'])
    C = [c for c in M['U'] if sv.Value(y[c])]
    Ts = [T for T in M['pats'] if sv.Value(w[T])]
    return val, bnd, sv.StatusName(st), time.time() - t0, C, Ts, M
if __name__ == '__main__':
    known = dict(tuple(map(int, l.split())) for l in open(sys.argv[3]))if len(sys.argv) > 3 else {}
    for N in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        v, b, st, t, C, Ts, M = solve(N)
        print(N, v, b, st, '%.1fs' % t, '|U|=%d pats=%d' % (len(M['U']), len(M['pats'])), 'known', known.get(N), 'OK' if known.get(N) in (None, v) else 'MISMATCH', flush=True)
