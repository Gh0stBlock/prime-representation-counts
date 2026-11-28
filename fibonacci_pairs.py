"""Independent exact CRT and ordered-pair check for Sun's A154257."""

from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, prod

L = 2880
DATA = (
    (11, 2), (47, 0), (19, 5), (17, 13), (5, 1), (61, 60),
    (31, 7), (7, 0), (3, 0), (2207, 0), (23, 5), (41, 7),
    (107, 1), (1103, 13), (2521, 2432), (181, 60), (2161, 610),
    (103681, 89), (541, 11), (109441, 75025), (241, 216), (3167, 1570),
    (1601, 1593), (769, 204), (20641, 938), (3041, 1012), (8641, 4996),
)


def log_phi_bounds():
    # log(phi) = 2 atanh(sqrt(5)-2). Bound every term by rationals.
    scale = 10**22
    root = isqrt(5 * scale**2)
    lo = Fraction(root, scale) - 2
    hi = lo + Fraction(1, scale)
    terms = 16
    def partial(x):
        return 2 * sum(x**(2*k+1) / (2*k+1) for k in range(terms))
    tail = 2 * hi**(2*terms+1) / ((2*terms+1) * (1-hi*hi))
    return partial(lo), partial(hi) + tail


def verify_historical_sample():
    n = 10000000005515
    limit = isqrt(n)
    sieve = bytearray([1]) * (limit+1)
    sieve[:2] = bytes(2)
    for q in range(2, isqrt(limit)+1):
        if sieve[q]:
            sieve[q*q::q] = bytes((limit-q*q)//q + 1)
    primes = [q for q in range(2, limit+1) if sieve[q]]

    @lru_cache(None)
    def odd_prime(p):
        if p < 3 or p % 2 == 0:
            return False
        for q in primes:
            if q*q > p:
                break
            if p % q == 0:
                return False
        return True

    fib = [0, 1]
    while fib[-1] < n:
        fib.append(fib[-1]+fib[-2])
    for first in (1, 2):
        values = fib[first:]
        count = sum(odd_prime(n-a-b) for a in values for b in values if (a|b) % 2)
        assert count == 57
        print(f"n = {n}, indices >= {first}: {count} ordered representations")


def verify():
    M, R = 2, 0
    for p, r in DATA:
        assert p > 2 and all(p % q for q in range(2, isqrt(p)+1))
        assert 0 <= r < p and M % p
        R += M * ((r-R) * pow(M, -1, p) % p)
        M *= p
    assert 0 <= R < M and R % 2 == 0 and all(R % p == r for p, r in DATA)
    fib = [0, 1]
    for _ in range(L):
        fib.append((fib[-1] + fib[-2]) % M)
    assert fib[L:] == [0, 1]
    odd = [a for a in fib[:L] if a % 2]
    even = [a for a in fib[:L] if a % 2 == 0]
    assert (len(even), len(odd)) == (960, 1920)
    # Each pair is retained with its multiplicity, including repeated residues.
    count = sum(gcd(R-a-b, M) == 1 for a in even for b in odd)
    assert count == 265766
    scale = Fraction(4 * count, L*L) * prod(Fraction(p, p-1) for p, _ in DATA)
    lo, hi = log_phi_bounds()
    lower, upper = scale / hi**2, scale / lo**2
    unit = 10**12
    floor = int(unit*lower)
    assert floor == int(unit*upper) and upper < Fraction(2)
    print("M =", M, "R =", R)
    print("mixed pairs =", count, "all ordered pairs =", 2*count)
    print("K times ln(phi)^2 =", scale)
    print(f"{floor}/{unit} < K < {floor+1}/{unit}")


if __name__ == "__main__":
    verify()
    verify_historical_sample()
