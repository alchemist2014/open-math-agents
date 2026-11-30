"""Independent witness check using a running rational sum and prime support."""
from gmpy2 import gcd, mpq, next_prime, primorial
from reciprocal import reciprocal_sum


last = 0
h = mpq(0)
p = 3
while p <= 997:
    n = 7 if p == 3 else p * (p - 1)
    h += reciprocal_sum(last + 1, n)
    num = h.numerator
    # The primorial has exactly the prime divisors of n!. Check multiplicity
    # separately, since a common prime divisor can occur more than once.
    support = gcd(num, primorial(n))
    certified = support == p and num % (p * p) != 0
    print(p, n, "verified" if certified else f"unresolved (support {support})")
    last = n
    p = int(next_prime(p))

p = 16843
assert next_prime(p - 1) == p
modulus = p**3
residue = sum(pow(k, -1, modulus) for k in range(1, p)) % modulus
print(f"H_({p}-1) mod {p}^3 = {residue}")
