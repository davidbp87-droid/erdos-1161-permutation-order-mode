# Erdős #1161 — most frequent permutation order, exact table to n = 200

**Outcome class: PARTIAL (finite computation).** Erdős Problem #1161 asks, for
f_k(n) = #{σ ∈ S_n : ord σ = k}, for which k f_k(n) is maximal. Beker
(arXiv:2510.11698, 2025) proved that for all sufficiently large n the unique
mode is the least k ≥ 1 with lcm(1,…,n−k) ∣ k (the "Beker candidate" below),
with max_k f_k(n) ~ (n−1)!. That asymptotic question is therefore already
answered; there is no prize attached to #1161 that we found. What remains
finite is the threshold: how large must n be before the mode always equals
the Beker candidate?

## Result

Exact modes for every n ≤ 200 (`results/modes.tsv`: n, mode k, exact
f_mode, runner-up k, exact f_runner, Beker candidate, exception flag,
mode probability; at n=2 there is a tie f_1=f_2=1, listed mode 2).

- Exceptions (mode ≠ Beker candidate) in 3 ≤ n ≤ 120: exactly 30,
  namely 6, 10, 12, 17, 18, 22, 23, 24, 25, 26, 27, 28, 29, 30, 34, 35,
  36, 42, 43, 44, 46, 47, 48, 54, 60, 67, 72, 84, 90, 120 — reproducing
  the previously published frontier in this repository (EPAD submission
  a9o0zx, VERIFIED 2026-12-26: table to n = 120, 30 exceptions;
  the n<=120 files results1161.csv/solve1161.py/verify.py are retained).
- **New: no exceptions in 121 ≤ n ≤ 200.** The mode equals the Beker
  candidate for every n in that range; e.g. mode(150) = 148 with
  probability exactly 1/148, mode(200) = 198. The last exception up to
  200 is n = 120, so any threshold in Beker's theorem is > 120 (already
  known) and, if the pattern persists, the threshold is at most 121 —
  this computation does not prove that; exceptions beyond 200 are not
  excluded.

## Method

1. `code/dp1.cpp` — DP over cycle lengths for the exponential-generating
   coefficients q_n(L) = f_L(n)/n!: adding m cycles of length l multiplies
   by 1/(m! l^m) and replaces the order L by lcm(L,l). Orders are encoded
   in 60 bits (unary exponent fields per prime ≤ 200), so lcm is bitwise
   OR. Long-double arithmetic; 25,585,114 states total, 886,231 distinct
   orders at n = 200. Top-5 orders per n in `results/dp1_top5.txt`.
   The minimum relative gap between mode and runner-up for 121 ≤ n ≤ 200
   is 0.51% (at n = 198), vastly above long-double rounding (~1e-19 per
   operation, all terms positive). A second run processing cycle lengths
   in reverse order (order 1,200,199,...,2) gives
   identical top-5 order lists for every n (max relative probability
   difference recorded in `results/dp1_rev.log`).
2. `code/exact_top.py` — exact integer counts for the top-5 orders by
   Möbius inversion: f_k(n) = Σ_{d∣k} μ(k/d) a_d(n), where a_d(n) counts
   permutations of order dividing d via the cycle-of-element-1 recurrence
   a_d(0)=1, a_d(n)=Σ_{l∣d} C(n−1,l−1)(l−1)! a_d(n−l). Exact ordering of
   the top 5 and agreement with DP probabilities are asserted.
3. `code/exact_dp_small.py` — second implementation, exact big-integer
   DP via the cycle-of-element-1 recurrence, agreeing for n<=80 with
   sum_k f_k(n)=n! checked. `code/verify.py` — independent checks: brute force over all
   permutations for n ≤ 8; exact mode/runner counts and Beker candidates
   recomputed for n = 1..200; exception counts; a negative control
   (tampered mode is detected).

## Reproduce

    g++ -O2 -std=c++17 -o dp1 code/dp1.cpp
    nice -n 10 ./dp1 200 > results/dp1_top5.txt      # ~90 s
    nice -n 10 ./dp1 200 1 > /tmp/dp1_rev.txt        # reverse order check
    python3 code/exact_top.py results/dp1_top5.txt results/modes.tsv
    python3 code/verify.py
    python3 code/exact_dp_small.py   # exact big-int DP, n<=80

## Novelty check (2026-12-28, before computing and again before publishing)

EPAD submission a9o0zx (VERIFIED 2026-12-26) is the published frontier:
exact table to n = 120, 30 exceptions, threshold > 120; it reports no OEIS
sequence of modes. OEIS A057731 is the triangle of f_k(n) values (linked
from the problem page via teorth/erdosproblems); no mode table beyond
n = 120 was found there or in its links. Searches of Zenodo/DataCite,
EPAD and teorth/erdosproblems for "1161" / most-frequent-order tables
found Beker's paper and the n ≤ 120 table only. A negative search is not
a priority claim.

## Disclosure

Signed David Balsa <davidbp87@gmail.com>; consent to publish: yes.
Produced with Muse (Meta) Spark 1.3; David authorised the work and did
not personally check the mathematics. No peer review.

## Adversarial notes

- In-place DP correctness: for fixed cycle length l, `used` runs
  descending and all m cycles of length l are added in one transition;
  targets have larger `used` and were already processed as sources in
  this round, and sources have not yet been updated in this round, so
  no cycle length is counted twice within a round.
- The float DP only identifies the top 5; their exact counts and order
  are proved by the Möbius computation. The only float-dependent claim
  is that no sixth order exceeds the mode; the mode/runner gap is
  >= 0.51% on 121..200 and the reverse-order DP reproduces the same
  top-5 lists, so a rounding error would need to exceed 0.5% relative
  (long double, all terms positive) to change the conclusion.
- Ties: f_1(2)=f_2(2)=1 is the only tie at the top for n<=200
  (mode strictly exceeds runner for 3<=n<=200, exact counts).

Repository: https://github.com/davidbp87-droid/erdos-1161-permutation-order-mode
