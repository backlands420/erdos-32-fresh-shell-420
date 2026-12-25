# Erdős #32: exact fresh-shell minima F(N) = 12 for every 321 ≤ N ≤ 420

Partial, computational result. It does **not** touch the asymptotic question of #32.

As in the Erdős Problem a Day working report on #32 (§2) and in our verified table for 3 ≤ N ≤ 320 (submission r5qbv2,
backlands420/erdos-32-fresh-shell-table), for N ≥ 3 let

F(N) = min { |C| : C ⊆ {0, …, ⌊(N−1)/2⌋}, every 1 ≤ m ≤ N has some c ∈ C with m + c prime }.

**Result.** **F(N) = 12 for every N from 321 to 420** (100 new exact values). Together with r5qbv2, F is now known exactly
for all 3 ≤ N ≤ 420; the value 12, first reached at N = 319, holds on the whole range 319–420. An optimal 12-element C for
every N is in `table_321_420.json` (e.g. N = 420: C = {3, 4, 8, 12, 16, 29, 31, 62, 66, 163, 191, 195}).

## Lower bounds

Parity lemma (from r5qbv2, re-proved by the reviewer): if m + c is an odd prime, m and c have opposite parity, and
m + c = 2 only for (m, c) = (1, 1), (2, 0). So the problem splits into an even-offset half covering odd m and an odd-offset
half covering even m, with the four cases x0 = [0 ∈ C], x1 = [1 ∈ C]; and, more simply, |C| ≥ minE(N) + minO(N), where
minE is the fewest even offsets covering all odd 3 ≤ m ≤ N and minO the fewest odd offsets covering all even 4 ≤ m ≤ N.

For every N in 321…420 the bound F(N) ≥ 12 is established by at least two independent methods (`RESULT.txt`):

1. **CaDiCaL 1.9.5 + totalizer** (pysat), parity decomposition, all N = 321…420 (`solvers/sat32.py`, `logs/sat_321_420.jsonl`).
2. **Reviewer's branch-and-bound** (pure Python, no SAT, no LP; validated against HiGHS and brute force), case-free relaxation
   above: for every N = 321…420 no 5 even offsets cover the odd m and no 5 odd offsets cover the even m
   (`check_reviewer/bnb.py`, `check_reviewer/bnb_321_420.jsonl`).
3. **DRAT certificates** for N = 321…362: own CNF writer (Sinz sequential counter), kissat 4.0.5, and every UNSAT
   (each of the 8 half-problems at k = 5) checked by drat-trim (`solvers/sat32k.py`, `logs/satk_drat_321_362.jsonl`;
   359 and 360 also re-run by the reviewer, `logs/satk_drat_359_360_reviewer_rerun.jsonl`, `check_reviewer/k_calls.log`).
4. **OR-Tools CP-SAT** OPTIMAL for N = 321…335 (`solvers/cpsat_parity.py`, `logs/dec_321_360.jsonl`).

`verify.py` (standard library) checks all 100 witnesses and that every N has at least two lower-bound methods; it writes `RESULT.txt`.

**Blind reviewer** (separate Claude instance, verdict CORRECT): re-proved the lemma; tested the Sinz and totalizer encodings
exhaustively for n ≤ 8 (6,144 checks, 0 mismatches); audited return-code and drat-trim parsing and the search logic; checked
every witness; wrote the branch-and-bound (method 2). Two minor defects it reported are fixed in `solvers/sat32k.py`
(exact `s VERIFIED` line test; the as-run file is `solvers/sat32k_as_run.py` — its logs show `s VERIFIED` on every call).

**Trust boundary:** N = 321…362 have DRAT-checked lower bounds; N = 363…420 rest on two independent exact solvers
(SAT and branch-and-bound), with no proof certificate.

Observation (not proved): F(N) is odd only at N = 8, 24, 90, 142, 318 up to 420, and constant 12 on 319–420.

Reproduce: `pip install python-sat && python3 solvers/sat32.py par 321 420 out.jsonl` (about 2 h single core);
`python3 check_reviewer/bnb.py` (about 10 min); `python3 verify.py`.

Tools: Claude Opus wrote and ran the programs. No human check is claimed.

## Second session (independent recheck, 25 Dec 2026)

A separate session, on another machine, with its own short script: all 100 optimal sets in `table_321_420.json` have 12
distinct offsets in {0, …, ⌊(N−1)/2⌋} and cover every 1 ≤ m ≤ N (N = 321…420, consecutive, none missing); `verify.py`
reruns cleanly and gives the same `RESULT.txt`. For N = 321 and N = 420 its own exhaustive search (most-constrained-first
branching, no SAT) confirms that no 5 even offsets cover the odd 3 ≤ m ≤ N and no 5 odd offsets cover the even
4 ≤ m ≤ N, so F ≥ 12 there by the parity lemma. It did not rerun the SAT solvers, drat-trim or the other 98 lower bounds.
Note: this F(N) (offsets at most ⌊(N−1)/2⌋, every 1 ≤ m ≤ N) is not the f(N) of submission xjtd39 (unrestricted shifts).
