# erdos-425

**Certified exact values of F(N) for Erdős Problem #425.** F(N) is the largest size of a set
A ⊆ {1, …, N} in which all products of two distinct elements are different (OEIS A400464).

Every value comes with a certificate in both directions:
- **Lower bounds:** a set A, checked against the definition by `code/verify_witnesses.py`.
- **Upper bounds:** DRAT proofs from kissat, checked by drat-trim, for a CNF built by
  `code/gen_reduced_cnf2.py`. That CNF rests on a short block lemma, proved in WRITEUP.md §2.

The method, the proofs and the status of each check are in [WRITEUP.md](WRITEUP.md).

## Files

| Path | What it is |
|---|---|
| `data/witnesses_*.txt` | `N F(N) a1 a2 …`, one line per N |
| `data/cert_needed_*.txt` | the (N, K) instances whose UNSAT proofs are needed (WRITEUP §3) |
| `data/cube_cert.log` | one line per proof job: CNF hash, kissat result, proof size, drat-trim verdict |
| `data/crosscheck_direct.log` | the definition-only CNF, N ≤ 50 |
| `code/model.py` | blocks, core, patterns and ratios (Lemma 2) |
| `code/gen_reduced_cnf2.py` | the reduced CNF |
| `code/gen_cnf.py` | the direct CNF from the definition (no lemma) |
| `code/cubes_z.py`, `code/make_cubes.sh` | the 256-cube split on ratio variables |
| `code/certify_cube.sh` | kissat with a binary DRAT proof, then drat-trim |
| `code/check_log.py` | checks that every needed proof job has a verified line |
| `code/verify_witnesses.py` | the witness checker |
| `code/test_atmost.py` | brute-force test of the cardinality encodings |

## Reproduce

Needs Python 3, kissat (github.com/arminbiere/kissat) and drat-trim (github.com/marijnheule/drat-trim).
Put them in `tools/kissat/build/kissat` and `tools/drat-trim/drat-trim`.

```bash
python3 code/verify_witnesses.py data/witnesses_1_110.txt
code/make_cubes.sh data/cert_needed_110.txt work/
ls -S work/*.cnf | xargs -P 4 -n 1 code/certify_cube.sh
python3 code/check_log.py data/cert_needed_110.txt data/cube_cert.log
```

The proofs total tens of GB, so they are not stored. Each one is regenerated and checked by
`certify_cube.sh`. Any single cube can be checked on its own: the CNF is deterministic, and its
SHA-256 prefix is in the log.

Made with Claude (Anthropic) in Claude Code, which found the method, wrote and ran the code and
drafted the text. No human mathematician has reviewed it yet.
