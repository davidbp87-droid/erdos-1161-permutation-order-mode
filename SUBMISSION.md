# Submission — Erdős #1161 (PARTIAL, finite computation)

From: David Balsa <davidbp87@gmail.com>
Consent to publish name and verdict: yes.
AI disclosure: Muse (Meta) Spark 1.3 produced the computation and text;
David authorised it and did not personally check the mathematics.
No peer review. No prize is claimed; #1161's asymptotic question was
already answered by Beker (arXiv:2510.11698).

Claim. Let f_k(n) count elements of S_n of order k. Extending the exact
mode table of submission a9o0zx in the same repository (n ≤ 120, 30 exceptions to the Beker
candidate "least k with lcm(1,…,n−k) ∣ k"), we compute the exact mode
and runner-up, with exact counts, for every n ≤ 200. There are no
exceptions in 121 ≤ n ≤ 200: the mode equals the Beker candidate
throughout that range (e.g. mode(150)=148, probability exactly 1/148;
mode(200)=198). The last exception up to 200 is n=120. This does not
prove the threshold is 121; exceptions beyond 200 are not excluded.

Method. DP over cycle lengths for q_n(L)=f_L(n)/n! in long double
(orders encoded in 60 unary-exponent bits, lcm = OR; 25.6M states),
minimum mode/runner relative gap 0.51% on 121..200; reverse-order DP
reproduces identical top-5 lists; exact top-5 counts by Möbius inversion
over a_d(n) (order-dividing-d counts); brute-force check n≤8; negative
control in the verifier. Package: README.md, code/, results/modes.tsv,
SHA256SUMS.

Repository: https://github.com/davidbp87-droid/erdos-1161-permutation-order-mode
