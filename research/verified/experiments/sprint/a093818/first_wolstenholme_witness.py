"""Locate the first possible index for 16843, then evaluate its prime support."""
from gmpy2 import gcd, primorial

from reciprocal import reciprocal_sum


p = 16843
prefix = [0]
for k in range(1, p):
    prefix.append((prefix[-1] + pow(k, -1, p * p)) % (p * p))


def possible_indices():
    for m in range(1, p):
        if prefix[m] % p:
            continue
        for r in range(p):
            if (prefix[m] // p + prefix[r]) % p == 0:
                yield p * m + r


n = next(possible_indices())
print(f"first candidate n={n}", flush=True)
num = reciprocal_sum(1, n).numerator
support = gcd(num, primorial(n))
print(f"prime support gcd={support}, numerator mod p^2={num % (p*p)}")
assert support == p and num % (p*p) != 0
