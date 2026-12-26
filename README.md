# Erdős #1161 — exact mode of the permutation-order distribution, n≤120

Finite computational partial result for Erdős problem #1161: f_k(n) counts
elements of S_n of order exactly k; for which k is f_k(n) maximal?
(Beker 2025: max_k f_k(n) ~ (n−1)!, and for large n the maximum is
attained exactly at the least k≥1 with lcm(1,…,n−k) | k. The problem is
solved.) This package does **not** solve the problem and claims no
prize; it gives the exact finite mode table and where it first agrees /
still disagrees with Beker's k.

## Results (exact big-integer DP)

`results1161.csv`: for every n≤120, the exact mode k (all ties), exact
max f_k(n), Beker's k, match flag, ratio max/(n−1)!, DP state count, and
a total check Σ_k f_k(n)=n!.

Headlines:
- For 3≤n≤120 the mode equals Beker's k for 88 of 118 values of n.
- Exceptions (mode ≠ Beker k): n = 6, 10, 12, 17, 18, 22–30, 34, 35, 36,
  42, 43, 44, 46, 47, 48, 54, 60, 67, 72, 84, 90, 120. So agreement is
  not yet permanent at n=120 (mode 120 vs Beker k=118 there); the longest
  agreement run in range is n=91..119.
- max_k f_k(n)/(n−1)! decreases from its peak 2.111… at n=8 toward 1,
  and is 1.033990 at n=120 — still strictly above 1, as it must be
  before the asymptotic regime.
- The mode is unique for every 3≤n≤120 (only tie in range: n=2, k=1,2).

Novelty (dated searches 2026-12-26, not a priority proof): OEIS A057731
(triangle T(n,k)=f_k(n)) displays rows only to about n=9 and no b-file
with a mode table was located in its Links; no Zenodo/DataCite or
erdosproblemaday mode table to n=120 was located, and no December-2026
claim for it was located (December-2026 Zenodo activity found was on the
neighbouring #1160). The problem itself is solved by Beker, not open.

## Method

`solve1161.py 120` (Python stdlib, exact integers, ~1 min): DP over the
cycle containing element 1, dp[s] = {lcm of cycle lengths : count}.

## Verification

`python3 verify.py` (stdlib): second independent implementation via
cycle-type partitions for n≤40 (mode and max compared); OEIS A057731
prefix rows; CSV consistency (Σ=n! flags, ratios, Beker k recomputed,
exception list); negative controls (n=6 mode≠Beker k, f_2(3)=3, ratio
>1 at n=120). See ADVERSARIAL.md.

## Authorship and disclosure

- Submitted by: David Balsa <davidbp87@gmail.com>
- Consent to publish: yes.
- AI disclosure: this work was carried out with Muse (Meta) Spark 1.3.
  David Balsa authorized the work and did not personally check the mathematics.
- Peer review: none. This is an unrefereed computational partial result;
  it does not claim a complete solution of the problem or any prize.

Repository (intended; creation blocked by GitHub anti-burst on
2026-12-26, package local at writing): https://github.com/davidbp87-droid/erdos-1161-permutation-order-mode
