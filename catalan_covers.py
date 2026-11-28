"""Check the two covering congruences using complete periods and integer gcds."""

from math import gcd, isqrt, lcm, prod

COVERS = [
    ('Lucas', (2, 4), 16180349231, 21811618290, 240,
     [(3,2), (7,4), (5,1), (19,18), (17,15), (23,19), (41,7), (31,12), (11,2)]),
    ('Fibonacci', (0, 2), 208641, 312018, 48,
     [(17,0), (19,2), (23,8), (3,0), (7,6)]),
]


def check(name, seed, residue, modulus, period, constraints):
    assert 0 <= residue < modulus and residue % 2 == 1
    assert modulus == 2 * prod(p for p, r in constraints)
    assert len({p for p, r in constraints}) == len(constraints)
    periods = []
    for p, r in constraints:
        assert p > 2 and all(p % k for k in range(2, isqrt(p)+1))
        assert residue % p == r
        start = tuple(v % p for v in seed)
        a, b = start
        for j in range(1, period+1):
            a, b = b, (4*b+a) % p
            if (a, b) == start:
                periods.append(j)
                break
        else:
            raise ValueError(f'period mismatch modulo {p}')
    assert lcm(*periods) == period
    a, b = seed
    for _ in range(period):
        assert gcd(residue-a, modulus) > 1
        a, b = b, (4*b+a) % modulus
    assert (a, b) == seed
    print(f'{name}: all {period} consecutive even-term index classes covered, modulus {modulus}.')


if __name__ == '__main__':
    for cover in COVERS:
        check(*cover)
