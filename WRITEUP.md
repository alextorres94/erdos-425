# Erdős #425: certified exact values of F(N), with checkable proofs of the upper bounds

F(N) is the largest size of a set A ⊆ {1, …, N} in which all products ab of two distinct elements
a < b are different (Formal Conjectures `ErdosProblems/425.lean`, OEIS A400464).

## 1. Claim

**Exact values of F(N) for every N ≤ 110, each with a certificate in both directions that can be
checked without trusting our search code.**

- **Lower bounds.** For every N we give a set A and check it directly against the definition
  (`code/verify_witnesses.py`, 20 lines of plain Python).
- **Upper bounds.** These come from UNSAT proofs in DRAT format, produced by kissat and checked by
  drat-trim. The proofs are for a reduced CNF, and the reduction rests on two short lemmas (§2).
  Its generator, `code/gen_reduced_cnf2.py`, is about 100 lines.

**Prior work.**
- OEIS A400464 lists F(N) for N ≤ 64.
- thpvz1437/erdos-425-distinct-products certified N ≤ 87 with a Python-replayable tree.
- Nicolas Fernando Martini, rolottr/erdos-425-exact-f2-n110 (25 Dec 2026; reviewed PARTIAL,
  submission rb2vkg), gave values for 88 ≤ N ≤ 110. Their upper bounds rest on runs of their own
  solver, which the reviewer could re-run only through N = 103. That repository also states and
  proves the smooth-core / big-prime ratio decomposition that is our Lemma 1 (§2).

Our values agree with all of them. What we add is the first independently checkable proofs of the upper bounds for 88 ≤ N ≤ 110.

No asymptotic statement is claimed.

## 2. The reduction

Let s = ⌊√N⌋, and let P be the set of primes p with s < p ≤ N.

For p ∈ P, the **block** of p is B_p = {up : 1 ≤ u ≤ m_p}, where m_p = ⌊N/p⌋ ≤ s. Two blocks are
disjoint, because a number divisible by two primes larger than √N exceeds N. The **core** U is
everything else, which is exactly the set of s-smooth numbers ≤ N.

For a set X of positive integers, write

  Q(X) = { a/b in lowest terms : a, b ∈ X, a < b },

and call X **valid** if all products of two distinct elements of X are different.

Given A ⊆ {1..N}, put C = A ∩ U and S_p = {u : up ∈ A} ⊆ {1, …, m_p}.

**Lemma 1** (Martini's "Exact Decomposition", rolottr/erdos-425-exact-f2-n110, 25 Dec 2026; we
give a proof for completeness). A is valid if and only if all three of these hold:
- C is valid;
- every S_p is valid;
- the sets Q(C) and Q(S_p), for p ∈ P, are pairwise disjoint.

*Proof.* Suppose ab = cd, where a, b, c, d ∈ A are distinct.

If none of the four lies in a block, they all lie in C, so C is not valid.

Otherwise, say a = up ∈ B_p. Then p divides cd.
- **p divides both c and d.** Then p² divides ab, so p divides b. All four lie in B_p, and
  dividing by p² gives a product collision inside S_p.
- **p divides exactly one of them, say c = u′p.** Then p does not divide b or d, because
  v_p(cd) = 1. So ub = u′d, with u ≠ u′ (as a ≠ c) and b ≠ d.
  - If b lies in a block B_q, then q > s ≥ u′ and q divides u′d, so q divides d. Writing b = vq
    and d = v′q gives u/u′ = v′/v. This is a common element of Q(S_p) and Q(S_q).
  - If b lies in the core, then d does too. If d were in some B_q, then q would divide ub, which
    is impossible because u < q and b is s-smooth. So u/u′ = d/b is a common element of Q(S_p)
    and Q(C).

Conversely, each failure of the three conditions gives a collision:
- a collision inside S_p multiplies by p² to a collision in A;
- a common ratio x/y = x′/y′ with x, y ∈ S_p and x′, y′ ∈ S_q gives (xp)(y′q) = (yp)(x′q), with
  four distinct numbers;
- the same argument works with the core in the place of one block. ∎

A **pattern** is a valid set T ⊆ {1, …, s} with |T| ≥ 2. Let cap_t = #{p ∈ P : m_p ≥ t}.

**Lemma 2.** F(N) ≥ K if and only if there exist:
- a valid C ⊆ U;
- a family 𝒯 of distinct patterns such that Q(C) and the Q(T), for T ∈ 𝒯, are pairwise disjoint;
- the Hall condition: #{T ∈ 𝒯 : max T ≥ t} ≤ cap_t for every t ≥ 2;
- a size condition: |C| + |P| + Σ_{T∈𝒯} (|T| − 1) ≥ K.

*Proof.*
- **(⇒)** Take a valid A with |A| ≥ K, and let 𝒯 = {S_p : |S_p| ≥ 2}. Two blocks cannot carry the
  same pattern, because they would share its nonempty Q. The map T ↦ p is injective, with
  max T ≤ m_p, which gives the Hall condition. Then |A| ≤ |C| + |P| + Σ(|T| − 1).
- **(⇐)** A pattern T fits exactly the blocks with m_p ≥ max T. These sets of blocks are nested,
  so the Hall condition is Hall's condition. Give the patterns, in decreasing order of max T, to
  the blocks in decreasing order of m_p. Give every other block S_p = {1}, whose Q is empty.
  Lemma 1 shows the resulting A is valid, and |A| = |C| + |P| + Σ(|T| − 1). ∎

**The CNF** (`code/gen_reduced_cnf2.py N K`) encodes Lemma 2 literally. Its variables are:
- y_c for c ∈ U, and w_T for each pattern T;
- z_r, "the patterns use the ratio r".

Its clauses are:
- (¬y_a ∨ ¬y_b ∨ ¬y_c ∨ ¬y_d) for each product collision ab = cd in U;
- w_T → z_r for r ∈ Q(T);
- (¬y_a ∨ ¬y_b ∨ ¬z_r) for core pairs with ratio r;
- an at-most-one over the w_T that share a ratio;
- the Hall at-most-cap_t constraints;
- the size condition, as an at-least constraint with weights |T| − 1, unfolded into |T| − 2 copies
  g ↔ w_T.

The at-most and at-least constraints use Sinz's sequential counter.
- Soundness of the counters: setting each counter variable to "at least j of the first i literals
  are true" satisfies every counter clause.
- `code/test_atmost.py` checks both counters against brute force for every n ≤ 6, every k, and
  every assignment.

An optimal (C, 𝒯) satisfies all clauses with z_r = OR of its w_T. So UNSAT at K means F(N) < K.

## 3. Which instances

F is nondecreasing, and F(N) ≤ F(N − 1) + 1, since removing N from a set loses at most one element.
- At a jump (F(N) = F(N − 1) + 1), the upper bound follows from the bound at N − 1.
- On a plateau F(a) = … = F(b) = v with a < b, the bound F(b) ≤ v covers the whole plateau.

So an UNSAT proof is needed only at the last N of each plateau of length ≥ 2. For N ≤ 110 that is
31 values of N.

For N ≥ 90 each instance is split into 256 cubes. A cube fixes the 8 ratio variables
z_{1/2}, z_{1/3}, z_{2/3}, z_{1/4}, z_{3/4}, z_{1/5}, z_{2/5}, z_{3/5}. The 256 sign patterns
cover all assignments, and each cube gets its own DRAT proof.

## 4. Checks

| Check | Result |
|---|---|
| Witnesses, all N ≤ 110 (`verify_witnesses.py`) | 110 / 110 pass |
| DRAT proofs (kissat → drat-trim), every needed instance and cube | 31 instances, 1561 proof jobs, all `s VERIFIED` (`check_log.py`): 3.9 h of solving and 7.7 h of checking on one core |
| Direct CNF from the definition alone (`gen_cnf.py`, no lemma), N ≤ 50: SAT at F, UNSAT at F + 1 | 50 / 50 agree |
| Counter encodings against brute force (`test_atmost.py`) | all pass |
| Values against OEIS (N ≤ 64), thpvz (N ≤ 87) and rolottr (Martini, N ≤ 110) | all agree |

**Notes on the data.**
- The witness for N = 108 is taken from rolottr/erdos-425-exact-f2-n110 and checked by us. Every
  other witness is ours.
  - Where F(N) = F(N−1), the witness for N − 1 is reused.
  - Where N is a prime and F(N) = F(N−1) + 1, N is added; a prime p > N/2 is in no collision.
- `data/known_110.txt` is rolottr's table, which we compared against.
- `data/cube_cert_raw.log` is the full run log. In the first part of the run, a logging bug lost
  drat-trim's verdict line, which starts with a carriage return, and 6 jobs were cut off by an edit
  to the script. All 87 of those jobs were regenerated and checked again. The regenerated CNFs have
  the same SHA-256 as the first time. `data/cube_cert.log` keeps the 1561 verified lines.
- Tools: kissat 4.0.5 (commit 33c079a), with `--unsat` and a binary DRAT proof. drat-trim commit
  2e3b2dc, with `-f`.
- **LRAT (added 30 Dec 2026, after review).** `code/make_lrat.sh CUBE.cnf` turns any cube's proof into
  LRAT (drat-trim `-L`) and checks it with lrat-check. The file can also be checked with the
  verified checker cake_lpr. For the hardest cube, N110_K50_0 (the most solving time among the
  cubes), the LRAT proof is 2.1 GB and lrat-check accepts it in 21 s (`data/lrat_check.log`). At
  about 225 MB compressed per cube, these files are too large for this repository. So we give the
  script and the hashes instead: the cube CNF, regenerated by `code/make_cubes.sh`, has the SHA-256
  logged in `data/cube_cert.log`.

## 5. Reproduce

See README.md.

## 6. Not claimed

No asymptotic result, and nothing about the constant c in F(N) = π(N) + (c + o(1)) N^{3/4}(log N)^{−3/2}.
