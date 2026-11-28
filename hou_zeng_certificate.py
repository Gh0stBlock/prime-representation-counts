"""Verify the 240 Fibonacci index classes using only integer arithmetic."""

from math import isqrt, prod


PRIMES = (3, 5, 7, 11, 17, 19, 23, 31, 41, 61, 107, 241,
          2161, 2521, 8641, 20641, 103681, 109441, 10783342081)
RESIDUE = 14697790551030878285697113040806793285124421814729
MODULUS = 4079185997709272305231473133911649596835217972212830
SCALE = 1000


def dimension_ceiling(prime):
    """Return ceil(1000 * log_p((p+1)/2)) without evaluating logarithms."""
    target = ((prime + 1) // 2) ** SCALE
    low, high = 0, SCALE
    while high - low > 1:
        mid = (low + high) // 2
        if prime ** mid < target:
            low = mid
        else:
            high = mid
    return high


def main():
    assert len(set(PRIMES)) == len(PRIMES)
    assert all(p >= 3 and p % 2 == 1 and
               all(p % d for d in range(3, isqrt(p) + 1, 2)) for p in PRIMES)
    assert 2 * prod(PRIMES) == MODULUS
    assert 0 < RESIDUE < MODULUS and RESIDUE % 2 == 1

    costs = {p: dimension_ceiling(p) for p in PRIMES}
    a, b = 0, 1
    worst_bound = 0
    for index in range(720):
        if index % 3 == 0:
            assert a % 2 == 0
            witnesses = sorted(costs[p] for p in PRIMES if (RESIDUE - a) % p == 0)
            assert len(witnesses) >= 2
            bound = witnesses[0] + witnesses[1] - SCALE
            worst_bound = max(worst_bound, bound)
        else:
            assert a % 2 == 1
        a, b = b, (a + b) % MODULUS
    assert (a, b) == (0, 1)
    assert worst_bound == 647
    print("All 240 index classes have two distinct prime witnesses.")
    print(f"Uniform intersection exponent at most {worst_bound}/{SCALE}.")


if __name__ == "__main__":
    main()
