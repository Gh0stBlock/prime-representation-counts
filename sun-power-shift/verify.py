"""Exact finite checks of the local periods, triangular normalization and divisor majorant."""
from collections import Counter
from fractions import Fraction
from math import gcd, lcm, prod

def primes_of(q):
    return [p for p in range(3,q+1,2) if q%p==0 and all(p%a for a in range(2,int(p**.5)+1))]

def order(q):
    r=1
    while pow(2,r,q)!=1 and q>1:r+=1
    return r

def shift_seq(k):
    return (1<<k)-k

def periodic_check(q):
    T=lcm(2,q,order(q))
    count=Counter((k%2,(pow(2,k,q)-k)%q) for k in range(1,T+1))
    assert len(count)==2*q and set(count.values())=={T//(2*q)}
    same=sum(v*(v-1)//2 for v in count.values())
    assert same==Fraction(T*T,4*q)-Fraction(T,2)
    return T

def check_tail(K,Y,L):
    g={1:Fraction(1)}
    for d in range(3,L+1,2):
        ps=primes_of(d)
        if prod(ps)==d:g[d]=Fraction(1,prod(p-2 for p in ps))
    exact=Fraction()
    upper=Fraction()
    seen=0
    for h in range(1,K):
        for d,weight in g.items():
            if d<=Y:continue
            a=gcd(d,(1<<h)-1)
            b=d//a
            hits=[i for i in range(1,K-h+1) if (shift_seq(i+h)-shift_seq(i))%d==0]
            assert not hits or h%a==0
            if hits:
                assert len({i%order(b) for i in hits})==1
            seen+=1
            if h%2==0:exact+=weight*len(hits)
    for a,ga in g.items():
        for b,gb in g.items():
            if Y<a*b<=L and gcd(a,b)==1:upper+=ga*gb/Fraction(a*order(b))
    upper+=sum(weight for d,weight in g.items() if Y<d<=L)/K
    assert exact/K**2<=upper
    return seen

if __name__=='__main__':
    qs=(1,3,5,7,9,11,15,21,33,35,39,45,55,65,77,91,105,165,231,273,385,455,1365,5187)
    lengths=[periodic_check(q) for q in qs]
    print(len(qs),'odd moduli including shared-order examples and prime powers;',
          sum(lengths),'full-period indices checked')
    seen=sum(check_tail(k,y,l) for k,y,l in ((23,1,41),(40,5,65),(61,17,105),(80,25,151)))
    print(seen,'(h,d) congruence checks; 4 exact weighted divisor majorants')
