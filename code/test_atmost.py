# brute-force test of the at-most/at-least encodings of gen_reduced_cnf2 on small cases
import itertools, subprocess, sys, os, importlib.util
src = open(os.path.join(os.path.dirname(__file__), 'gen_reduced_cnf2.py')).read()
fn = src[src.index("def atleast"):src.index("for L in pending_amo")]
for n in range(1, 7):
    for k in range(0, n + 1):
        for mode in ('atmost', 'atleast'):
            for bits in itertools.product([0, 1], repeat=n):
                g = {'cl': [], 'nv': n}
                exec("def new():\n global nv\n nv += 1\n return nv\n" + fn, g)
                g[mode](list(range(1, n + 1)), k)
                units = [[i + 1] if b else [-(i + 1)] for i, b in enumerate(bits)]
                cnf = g['cl'] + units
                # tiny brute-force SAT over aux vars via kissat
                txt = f"p cnf {g['nv']} {len(cnf)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cnf)
                r = subprocess.run([sys.argv[1], '-q'], input=txt, capture_output=True, text=True).stdout
                sat = 's SATISFIABLE' in r
                want = (sum(bits) <= k) if mode == 'atmost' else (sum(bits) >= k)
                assert sat == want, (mode, n, k, bits)
print("encodings OK")
