Erdős #32 context (erdosproblemaday.com working report on #32, §2). For N >= 3:
F(N) = min |C| over C ⊆ {0,...,floor((N-1)/2)} such that every 1 <= m <= N has some c in C with m + c prime.
Already verified earlier (submission r5qbv2): F(N) exactly for 3 <= N <= 320 (F = 10 for 143..317, 11 at 318, 12 at 319, 320).
NEW claim: F(N) = 12 for every 321 <= N <= 360. (Also computed with one solver only, not claimed: F(N) = 12 for 361..420.)
Parity lemma: for odd primes, even offsets cover only odd m (plus m=2 via c=0), odd offsets only even m (plus m=1 via c=1); so with
x0=[0 in C], x1=[1 in C], F(N) = min over (x0,x1) of A(x0,x1)+B(x0,x1), two independent half problems.
Methods: (1) sat32.py = CaDiCaL 1.9.5 (pysat) + totalizer, parity decomposition (written earlier by a blind referee): sat_321_420.jsonl;
(2) sat32k.py = own CNF writer (Sinz sequential counter), kissat 4.0.5 solver (/root/w/80/tools/kissat), every UNSAT checked by drat-trim
(/root/w/80/tools/src/drat-trim-master/drat-trim): satk_0/1/2.jsonl give per-N the 4 combos' exact half optima [A,B] and a witness;
(3) CP-SAT (cpsat_parity.py) on 321..335 (dec_321_360.jsonl) and 330.
