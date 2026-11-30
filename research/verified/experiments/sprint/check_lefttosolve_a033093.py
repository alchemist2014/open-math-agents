"""Independent bounded checks for the local A033093 research note."""

from itertools import accumulate
from math import comb, gcd


def zero_digits(n, base):
    zeros = 0
    while n:
        n, digit = divmod(n, base)
        zeros += digit == 0
    return zeros


def check_counts():
    max_bits = 12
    terms = [sum(zero_digits(n, b) for b in range(2, n + 2))
             for n in range(1, 2**max_bits)]
    assert [i for i, a in enumerate(terms, 1) if a == 1] == [2, 3, 7]
    assert all(a >= zero_digits(n, 2) + 1
               for n, a in enumerate(terms, 1) if n > 2)
    for t in range(max_bits + 1):
        exceptional = list(accumulate(int(n >= 3 and a <= t)
                                      for n, a in enumerate(terms, 1)))
        for bits in range(1, max_bits + 1):
            bound = sum(comb(bits, j) for j in range(1, min(bits, t) + 1))
            assert exceptional[2**bits - 2] <= bound
            # The unrestricted binary counting step is an equality.
            assert sum(zero_digits(n, 2) < t for n in range(1, 2**bits)) == bound
    print("Direct A033093 values for n=1..4095; dyadic bounds for L=1..12, T=0..12 passed.")


def check_exponents():
    exceptions = {11, 17, 29, 53, 71, 89, 119, 137, 173, 179}
    tests = [(3, 1), (3, 2), (5, 1), (10, 1)]
    covered = set()
    for k in range(7, 2001):
        if gcd(k, 180) != 1:
            continue
        n = 2**k - 1
        has_witness = any(n // base**position % base == 0 for base, position in tests)
        assert has_witness == (k % 180 not in exceptions)
        if has_witness:
            covered.add(k % 180)
    assert len(covered) == 38
    # These are untested by the four positions, not numerical counterexamples.
    print("Four digit positions for every exponent k=7..2000 coprime to 180 passed; 38 classes.")


def check_ternary_periods():
    for digits in range(2, 13):
        modulus = 3**digits
        period = 2 * 3**(digits - 1)
        residue = 1
        seen = set()
        histogram = [0] * (digits + 1)
        for k in range(period):
            assert residue not in seen
            seen.add(residue)
            if gcd(k, period) == 1:
                tail = residue - 1
                zeros = 0
                for _ in range(digits):
                    tail, trit = divmod(tail, 3)
                    zeros += trit == 0
                histogram[zeros] += 1
            residue = 2 * residue % modulus
        assert residue == 1 and len(seen) == period
        # The two possible endings are 01 and 11. The higher digits are free.
        high = [comb(digits - 2, j) * 2**(digits - 2 - j)
                for j in range(digits - 1)]
        assert histogram == [a+b for a, b in zip(high + [0, 0], [0] + high + [0])]
    print("Exact order and every zero-count frequency for each ternary period d=2..12 passed.")


def check_digit_moments():
    maximum = 131072
    pairs = 0
    for base in range(2, 25):
        counts = [0]
        digits = 0
        while base * len(counts) <= maximum:
            digits += 1
            # Enumerate padded words by their leading digit, including zero.
            counts = [z + 1 for z in counts] + counts * (base - 1)
            size = len(counts)
            assert size == base**digits
            assert sum(counts) * base == size * digits
            assert sum((base*z - digits)**2 for z in counts) == size * digits * (base-1)
            # Independent conversion, including every zero in the padding.
            for residue, expected in enumerate(counts):
                value, z = residue, 0
                for _ in range(digits):
                    value, digit = divmod(value, base)
                    z += digit == 0
                assert z == expected
            pairs += 1
    print(f"Zero-count means and variances passed for all {pairs} base/depth pairs "
          f"with 2<=base<=24 and base**depth<={maximum}.")


if __name__ == "__main__":
    check_counts()
    check_exponents()
    check_ternary_periods()
    check_digit_moments()
