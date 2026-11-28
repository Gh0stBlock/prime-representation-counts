"""Check the Fibonacci cells and digit inequalities used for the Catalan window."""
import json
from math import prod
from pathlib import Path

from flint import fmpz


def verify():
    source = Path(__file__).with_name('all-weighted-10080-665-1340.json')
    rows = json.loads(source.read_text())
    residues = {int(p): r for p, r in rows.items()}
    assert len(rows) == len(residues) == 48
    assert all(p > 2 and fmpz(p).is_prime() and 0 <= r < p for p, r in residues.items())
    modulus = prod(residues)
    residue = sum(v*(modulus//p)*pow(modulus//p, -1, p)
                  for p, v in residues.items()) % modulus
    bounds = {}
    for p in residues:
        target = ((p+1)//2)**1000
        lo, hi = 0, 1000
        while lo+1 < hi:
            mid = (lo+hi)//2
            if p**mid >= target:
                hi = mid
            else:
                lo = mid
        bounds[p] = hi
    fib, following = 0, 1
    worst = 0
    for s in range(10080):
        hits = [p for p in residues if fib % p == residues[p]]
        assert hits and (residue-fib) % modulus not in residues
        if s % 3 == 0:
            upper = sorted(bounds[p] for p in hits)
            assert len(upper) >= 2
            worst = max(worst, upper[0]+upper[1]-1000)
            assert any(p <= 23 and ((p+1)//2)**5 < p**4 for p in hits)
        fib, following = following, (fib+following) % modulus
    assert (fib, following) == (0, 1)
    assert 3*worst < 2000
    print('Verified 10080 cells, including 3360 double covers. Upper exponent:', worst, '/ 1000.')


if __name__ == '__main__':
    verify()
