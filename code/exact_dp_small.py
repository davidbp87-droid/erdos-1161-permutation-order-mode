#!/usr/bin/env python3
"""Second implementation, exact big integers, n<=80.
q_n(L)=f_L(n): cycle of element 1 has length l (C(n-1,l-1)(l-1)! ways),
rest arbitrary: f(n)[lcm(L,l)] += C(n-1,l-1)(l-1)! f(n-l)[L]."""
import math
from collections import defaultdict
N=80
F=[None]*(N+1); F[0]={1:1}
for n in range(1,N+1):
    d=defaultdict(int)
    for l in range(1,n+1):
        w=math.comb(n-1,l-1)*math.factorial(l-1)
        for L,c in F[n-l].items():
            d[L*l//math.gcd(L,l)]+=w*c
    assert sum(d.values())==math.factorial(n)
    F[n]=dict(d)
rows={}
for line in open('results/modes.tsv'):
    if line.startswith('n\t'): continue
    t=line.split('\t'); rows[int(t[0])]=(int(t[1]),int(t[2]))
for n in range(1,N+1):
    mode=max(F[n].items(),key=lambda kv:kv[1])
    assert rows[n][1]==mode[1] and F[n][rows[n][0]]==mode[1], n
print(f"exact big-int DP agrees with modes.tsv for n=1..{N} (sum f_k=n! checked)")
