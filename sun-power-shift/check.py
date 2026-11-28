"""Finite checks of the local distributions, the sieve comparison and the numeric bound."""
from collections import Counter
from fractions import Fraction
from math import gcd, lcm, prod


def prime_factors(n):
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def order_two(p):
    value = 2 % p
    order = 1
    while value != 1:
        value = 2 * value % p
        order += 1
    return order


def check_periods():
    moduli = total = 0
    for d in range(1, 201):
        factors = prime_factors(d)
        if prod(factors) != d:
            continue
        period = lcm(d, *(order_two(p) for p in factors if p > 2))
        period = lcm(2, period)
        counts = Counter()
        power = 1 % d
        for k in range(1, period + 1):
            power = 2 * power % d
            counts[k % 2, (power - k) % d] += 1
        for parity in (0, 1):
            for r in range(d):
                expected = (period // lcm(2, d) if (r - parity) % gcd(2, d) == 0 else 0)
                assert counts[parity, r] == expected
        moduli += 1
        total += period
    print('periods:', moduli, 'squarefree moduli through 200;', total, 'indices')


def check_sieve_bound():
    cut = 100
    factors = [prime_factors(d) for d in range(1, cut + 1)]
    def weight_sum(difference):
        result = 0
        for d, primes in enumerate(factors, start=1):
            if prod(primes) == d:
                nu = [1 if difference % p == 0 else 2 for p in primes]
                result += prod(Fraction(r, p-r) for r, p in zip(nu, primes))
        return result
    baseline = weight_sum(2)
    for difference in range(2, 402, 2):
        correction = prod(Fraction(p-1, p-2) for p in prime_factors(difference) if p > 2)
        assert weight_sum(difference) * correction >= baseline
    print('large-sieve comparison: 200 even differences at cutoff 100')


def check_progression_tuples():
    # Each prime only sees the selected class modulo its local wheel.
    seen = 0
    for modulus in range(1, 21):
        for target in range(modulus):
            for size in range(2, 7):
                radical = prod(prime_factors(modulus))
                wheel = prod(set(prime_factors(modulus)) | {p for p in (2,3,5) if p <= size})
                residue = (1-target) % radical
                intercepts = [target + residue + wheel*j for j in range(1, size+1)]
                assert all(gcd(b, modulus) == 1 for b in intercepts)
                for prime in (2,3,5,7,11,13,17,19,23):
                    assert any(all((modulus*t + b) % prime for b in intercepts)
                               for t in range(prime))
                seen += 1
    print('progression tuple selection:', seen, 'modulus/class/size combinations')


def log_bounds(x):
    z = (x-1)/(x+1)
    partial = sum(Fraction(2, 2*j+1) * z**(2*j+1) for j in range(25))
    error = 2*z**51 / (51*(1-z*z))
    return partial, partial+error


def check_constant():
    t = Fraction(267, 250)
    lo2, hi2 = log_bounds(Fraction(2))
    lo_t, _ = log_bounds(t)
    lo_u, hi_u = 1/hi2, 1/lo2
    hi_v = (t-1)*hi_u
    result = (14*lo_u*(1+lo_t)-4*hi_u**2-8*hi_u*hi_v-8*hi_v**2)/56
    assert result > Fraction(2141385, 10000000)
    for y in range(300):
        assert 56 * int(y > 0) >= 14*y - y*(y-1)
    print('certified lower density > 0.2141385; rounded value', float(result))


if __name__ == '__main__':
    check_periods()
    check_sieve_bound()
    check_progression_tuples()
    check_constant()
