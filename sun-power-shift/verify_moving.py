"""Exact checks for the moving-interval density and the direction of the sieve comparison."""
from fractions import Fraction as F
from math import prod

def log_interval(x, count=35):
    z=(x-1)/(x+1)
    assert 0<z<1
    low=2*sum(z**(2*j+1)/(2*j+1) for j in range(count))
    high=low+2*z**(2*count+1)/((2*count+1)*(1-z*z))
    return low,high

def density_interval(T):
    l0,l1=log_interval(F(2))
    h0,h1=log_interval(T)
    U0,U1=1/l1,1/l0
    c=4+8*(T-1)+8*(T-1)**2
    return (14*U0*(1+h0)-c*U1**2)/56,(14*U1*(1+h1)-c*U0**2)/56

def decimal_bracket(lo,hi,places):
    scale=10**places
    a=lo.numerator*scale//lo.denominator
    b=-((-hi.numerator*scale)//hi.denominator)
    return tuple(f'{n//scale}.{n%scale:0{places}d}' for n in (a,b))

def sieve_weights(Z,D):
    pm=[i for i in range(2,Z+1) if all(i%j for j in range(2,i))]
    # Explicitly build squarefree coefficients and the full normalization.
    coefficients={1:F(1)}
    mass=F(1)
    for p in pm:
        nu=1 if D%p==0 else 2
        w=F(nu,p-nu)
        mass*=1+w
        ds=[(p*d,v*w) for d,v in coefficients.items() if p*d<=Z]
        coefficients.update(ds)
    return sum(coefficients.values()),mass

if __name__=='__main__':
    for t in (F(267,250),F(10679265,10**7)):
        lo,hi=density_interval(t)
        assert lo>F(2141385,10**7)
        print('T',t,'density in',decimal_bracket(lo,hi,15))
    cases=0
    primes=(3,5,7,11,13,17)
    for m in range(1<<len(primes)):
        removed=[p for j,p in enumerate(primes) if m>>j&1]
        D=2*prod(removed)
        f=prod(F(p-1,p-2) for p in removed)
        for Z in (2,3,5,7,10,16,21,44,70,99,145):
            base,mass2=sieve_weights(Z,2)
            altered,massD=sieve_weights(Z,D)
            fz=prod(F(p-1,p-2) for p in removed if p<=Z)
            assert mass2/massD==fz
            assert altered/massD>=base/mass2
            assert altered>=base/fz>=base/f
            cases+=1
    print(cases,'exact truncated-mass, monotonicity and denominator tests passed')
