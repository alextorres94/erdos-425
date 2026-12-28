import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from solve_cpsat import solve
from model import build
# rebuild the full set A from core C and chosen patterns: patterns go to the blocks with the
# largest N//p first (greedy assignment, valid by the Hall condition); other blocks get {p}.
def full_set(N, C, Ts, M):
    big = sorted(M['big'], key=lambda p: -(N // p))
    A = list(C); Ts = sorted(Ts, key=lambda T: -max(T)); i = 0
    for p in big:
        if i < len(Ts) and max(Ts[i]) <= N // p: A += [u * p for u in Ts[i]]; i += 1
        else: A.append(p)
    assert i == len(Ts)
    return sorted(A)
if __name__ == '__main__':
    for N in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        v, b, st, t, C, Ts, M = solve(N)
        A = full_set(N, C, Ts, M)
        print(N, v, *A, flush=True)
