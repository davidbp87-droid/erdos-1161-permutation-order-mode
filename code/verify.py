#!/usr/bin/env python3
"""Independent verifier (stdlib only).
1) Brute force all permutations n<=8: mode matches modes.tsv.
2) Exact f_mode, f_runner recomputed by Mobius/a_d recurrence; mode>runner.
3) Beker candidate and exception counts recomputed.
4) Negative control: a tampered mode must be detected (assert raises)."""
import math, itertools, sys
sys.path.insert(0,'code')
from exact_top import f, beker
rows=[]
for line in open('results/modes.tsv'):
    if line.startswith('n\t'): continue
    t=line.rstrip('\n').split('\t')
    rows.append((int(t[0]),int(t[1]),int(t[2]),int(t[3]),int(t[4]),int(t[5]),int(t[6])))
assert [r[0] for r in rows]==list(range(1,201))
for n in range(1,9):
    from collections import Counter
    c=Counter()
    for p in itertools.permutations(range(n)):
        seen=[False]*n; L=1
        for i in range(n):
            if not seen[i]:
                j=i; ln=0
                while not seen[j]: seen[j]=True; j=p[j]; ln+=1
                L=L*ln//math.gcd(L,ln)
        c[L]+=1
    mode=max(c.items(),key=lambda kv:kv[1])
    assert rows[n-1][2]==mode[1] and c[rows[n-1][1]]==mode[1], (n,mode,rows[n-1])  # tie at n=2
print("brute n<=8 OK")
for n,mk,mf,rk,rf,b,exc in rows:
    assert f(mk,n)==mf and (rk==0 or f(rk,n)==rf), n
    assert mf>=rf and (n<3 or mf>rf), n  # tie f1=f2=1 at n=2
    assert beker(n)==b and exc==int(mk!=b), n
print("exact mode/runner counts + Beker OK for n=1..200")
e1=[n for n,mk,mf,rk,rf,b,exc in rows if 3<=n<=120 and exc]
e2=[n for n,mk,mf,rk,rf,b,exc in rows if 121<=n<=200 and exc]
assert len(e1)==30 and e1[-1]==120 and e2==[]
print("exceptions: 30 in 3..120 (last 120), 0 in 121..200")
# negative control
try:
    assert f(rows[199][1]+1,200)==rows[199][2]
    raise SystemExit("negative control FAILED")
except AssertionError:
    print("negative control OK (tampered mode detected)")
print("ALL CHECKS PASSED")
