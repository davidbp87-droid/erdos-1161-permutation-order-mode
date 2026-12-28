#!/usr/bin/env python3
"""Exact f_k(n) for the top-5 orders from DP1, via Mobius inversion.
a_d(n) = #{sigma in S_n : ord | d}; cycle of element 1 has length l|d:
a_d(0)=1, a_d(n)=sum_{l|d,l<=n} C(n-1,l-1)(l-1)! a_d(n-l).
f_k(n)=sum_{d|k} mu(k/d) a_d(n).  Exact big integers, stdlib only."""
import math, sys
N=200
primes=[];width=[]
for i in range(2,N+1):
    if all(i%p for p in primes if p*p<=i):
        primes.append(i); w=0; v=i
        while v<=N: w+=1; v*=i
        width.append(w)
off=[];o=0
for w in width: off.append(o);o+=w
def decode(c):
    k=1
    for p,w,of in zip(primes,width,off):
        e=bin((c>>of)&((1<<w)-1)).count('1'); k*=p**e
    return k
def divisors(k):
    ds=[1]; x=k; p=2
    while p*p<=x:
        if x%p==0:
            e=0
            while x%p==0: x//=p; e+=1
            ds=[d*p**j for d in ds for j in range(e+1)]
        p+=1 if p==2 else 2
    if x>1: ds=ds+[d*x for d in ds]
    return sorted(ds)
def mu(k):
    if k==1: return 1
    x=k; r=0; p=2
    while p*p<=x:
        if x%p==0:
            x//=p; r+=1
            if x%p==0: return 0
        p+=1 if p==2 else 2
    if x>1: r+=1
    return -1 if r%2 else 1
from functools import lru_cache
@lru_cache(maxsize=None)
def a(d,n):
    if n==0: return 1
    return sum(math.comb(n-1,l-1)*math.factorial(l-1)*a(d,n-l)
               for l in divisors(d) if l<=n)
def f(k,n):
    return sum(mu(k//d)*a(d,n) for d in divisors(k))
def beker(n):
    for k in range(1,n+1):
        L=1
        for i in range(1,n-k+1): L=L*i//math.gcd(L,i)
        if k%L==0: return k
def main(inp,outp):
    rows=[]
    for line in open(inp):
        t=line.split(); n=int(t[0])
        tops=[(decode(int(t[2+2*i])),float(t[3+2*i])) for i in range((len(t)-2)//2)]
        exact=[(k,f(k,n)) for k,_ in tops]
        # exact order must match DP order
        assert exact==sorted(exact,key=lambda kv:-kv[1]), (n,exact)
        for (k,p),(k2,fc) in zip(tops,exact):
            assert abs(fc/math.factorial(n)-p) < 1e-12*max(p,1e-30), (n,k)
        rows.append((n,tops,exact))
    with open(outp,'w') as fh:
        fh.write("n\tmode_k\tf_mode\trunner_k\tf_runner\tbeker_k\texception\tmode_prob\n")
        for n,tops,exact in rows:
            b=beker(n)
            fh.write(f"{n}\t{exact[0][0]}\t{exact[0][1]}\t{exact[1][0] if len(exact)>1 else 0}\t{exact[1][1] if len(exact)>1 else 0}\t{b}\t{int(exact[0][0]!=b)}\t{tops[0][1]:.18e}\n")
    exc=[n for n,t,e in rows if 3<=n<=120 and e[0][0]!=beker(n)]
    exc2=[n for n,t,e in rows if 121<=n<=200 and e[0][0]!=beker(n)]
    print("exceptions 3..120:",len(exc),exc)
    print("exceptions 121..200:",len(exc2),exc2)
    print("last exception <=200:",max([n for n,t,e in rows if n>=3 and e[0][0]!=beker(n)]))
if __name__=="__main__":
    main(sys.argv[1],sys.argv[2])
