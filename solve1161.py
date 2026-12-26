#!/usr/bin/env python3
"""Erdos #1161: exact mode of permutation order distribution in S_n, n<=120.
DP over cycle containing element 1: dp[s] = {lcm of cycle lengths: count}.
Exact big integers throughout."""
import math, sys
from collections import defaultdict
N = int(sys.argv[1]) if len(sys.argv) > 1 else 120
dp = [None]*(N+1); dp[0] = {1: 1}
for s in range(1, N+1):
    d = defaultdict(int)
    for j in range(1, s+1):
        ways = math.comb(s-1, j-1)*math.factorial(j-1)
        for l, c in dp[s-j].items():
            d[math.lcm(l, j)] += ways*c
    dp[s] = dict(d)
print("n,mode_k,max_f,beker_k,match,ratio_max_over_(n-1)!,states,total_check")
for n in range(1, N+1):
    mx = max(dp[n].values())
    ks = sorted(k for k, v in dp[n].items() if v == mx)
    bk = next((k for k in range(1, n+2)
               if k % math.lcm(*range(1, max(2, n-k+1))) == 0), None) if n > 2 else None
    ratio = mx/math.factorial(n-1) if n > 1 else 1.0
    total_ok = (sum(dp[n].values()) == math.factorial(n))
    print(f"{n},{'|'.join(map(str,ks))},{mx},{bk},{int(ks==[bk])},{ratio:.12f},{len(dp[n])},{int(total_ok)}")
