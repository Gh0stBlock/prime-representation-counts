"""Check the Fibonacci wheel and Lucas primality certificates with standard Python."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
PERIOD = 10080
INCIDENCE_DIGEST = "46ae238b1bde87ddb8a051ccc01d39e15473f2a8ff35212b3ceee18410bbdf60"


def fibonacci_pair(index, modulus):
    a, b = 0, 1
    for bit in bin(index)[2:]:
        even = a * (2*b-a) % modulus
        odd = (a*a+b*b) % modulus
        a, b = (odd, (even+odd) % modulus) if bit == "1" else (even, odd)
    return a, b


def main():
    if not __debug__:
        raise RuntimeError("Run the checker with assertions enabled.")
    rows = json.loads((HERE / "all-weighted-10080-665-1340.json").read_text(),
                      object_pairs_hook=list)
    residues = {int(key): value for key, value in rows}
    assert len(rows) == len(residues) == 48
    certificates = json.loads((HERE / "primality.json").read_text())

    @lru_cache(None)
    def is_certified_prime(p):
        if p == 2:
            return True
        assert p > 2
        witness, factors = certificates[str(p)]
        assert prod(q**e for q, e in factors) == p-1
        assert all(2 <= q < p and e > 0 and is_certified_prime(q) for q, e in factors)
        assert pow(witness, p-1, p) == 1
        assert all(gcd(pow(witness, (p-1)//q, p)-1, p) == 1 for q, _ in factors)
        return True

    primes = sorted(residues)
    upper = {}
    for p in primes:
        assert p > 2 and is_certified_prime(p) and 0 <= residues[p] < p
        assert fibonacci_pair(PERIOD, p) == (0, 1)
        target = ((p+1)//2)**1000
        upper[p] = next(j for j in range(1001) if p**j >= target)

    counts = Counter()
    digest = sha256()
    double_cells = 0
    worst_pair = 0
    largest_small_prime = 0
    for s in range(PERIOD):
        hits = [p for p in primes if fibonacci_pair(s, p)[0] == residues[p]]
        assert hits
        counts[len(hits)] += 1
        digest.update((str(s)+" "+",".join(map(str, hits))+"\n").encode("ascii"))
        if s % 3 == 0:
            double_cells += 1
            costs = sorted(upper[p] for p in hits)
            assert len(costs) >= 2
            worst_pair = max(worst_pair, costs[0]+costs[1]-1000)
            small = min(hits)
            assert ((small+1)//2)**5 < small**4
            largest_small_prime = max(largest_small_prime, small)

    assert digest.hexdigest() == INCIDENCE_DIGEST
    assert sum(counts.values()) == PERIOD and double_cells == 3360
    assert worst_pair == 665 and largest_small_prime == 23
    print(f"Verified {len(primes)} primes and {PERIOD} Fibonacci cells.")
    print(f"{double_cells} even cells. Two-prime exponent at most {worst_pair}/1000.")


if __name__ == "__main__":
    main()
