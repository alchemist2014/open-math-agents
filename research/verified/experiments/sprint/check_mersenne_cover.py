"""Check a(M_k) >= 2 for k >= 5 coprime to 6.

The default ceiling is 10**12. Use --audit-large for the second implementation
of the 10**22 verification. Both modes work in residue classes.
"""

import sys
from math import gcd


def surviving_classes(max_depth=20):
    # Pair the exponent modulo ord(2,9) with its power of two modulo 9.
    # k=1 mod 6 already has M_k ending in ternary 01.
    classes = [(5, 5)]
    period, modulus = 6, 9
    for depth in range(3, max_depth + 1):
        modulus *= 3
        factors = [pow(2, j * period, modulus) for j in range(3)]
        # Recompute powers for the lifted representatives (the old moduli
        # lost the next trit). The three lifts differ by the factors above.
        tests = []
        for v in range(1, depth // 2 + 1):
            if depth % v:
                continue
            places = depth // v
            for u in range(16):
                b = 2**u * 3**v
                if 2**u > 3**(depth-v):
                    continue
                odd_part = 3**depth
                two_part = 2**(u * places)
                tests.append((pow(two_part, -1, odd_part), two_part, b**(places - 1)))
        remaining = []
        for k, previous in classes:
            first = pow(2, k, modulus)
            assert first % (modulus // 3) == previous
            for j, factor in enumerate(factors):
                power = first * factor % modulus
                # By CRT, M_k modulo b**places is the following representative.
                if any(two * (power * inverse % modulus) - 1 < place
                       for inverse, two, place in tests):
                    continue
                remaining.append((k + j * period, power))
        period *= 3
        classes = remaining
        if depth == 20:
            assert len(classes) == 650 and period == 2 * 3**19
    return sorted(k for k, _ in classes), period


def direct_witness(k):
    # Check actual digits only. M_k is computed explicitly for the small cases.
    small = 2**k - 1 if k < 400 else None
    for b in (3, 5, 6, 7, 10, 11, 13, 17, 19):
        if small is not None and b >= small:
            continue
        places = 128 if k >= 1024 else 40
        if small is None:
            assert b**places < 2**min(k, 1024) - 1
            tail = (pow(2, k, b**places) - 1) % b**places
        else:
            tail = small
        for _ in range(places):
            if small is not None and tail == 0:
                break
            tail, digit = divmod(tail, b)
            if digit == 0:
                return True
    return False


def main():
    limit = 10**12
    for k in range(5, 400):
        if gcd(k, 6) == 1:
            assert direct_witness(k), k
    classes, period = surviving_classes()
    # For k>=400 every tested position exists and the power of 2 vanishes
    # modulo the 2-primary factor. Distinct bases b and M_k each supply a zero.
    assert 2**400 - 1 > (2**15)**20 * 3**20
    tested = 0
    for residue in classes:
        first = residue if residue >= 400 else residue + period
        for k in range(first, limit + 1, period):
            assert direct_witness(k), k
            tested += 1
    print(f"Passed through {limit:,}; {len(classes)} remaining classes modulo {period:,}; "
          f"{tested:,} individual large exponents verified.")


def direct_lookup(q, digits):
    """Mark exponents by ordinary base conversion of an actual periodic residue."""
    import numpy as np
    period = (q - 1) * q**(digits - 1)
    valid = np.zeros(period, dtype=bool)
    for u in range(4):
        base = 2**u * q
        modulus = base**digits
        assert modulus < 2**63 and period >= 1024 and 2**1023 > modulus
        power = pow(2, period, modulus)
        first = power
        tails = np.empty(period, dtype=np.uint64)
        for k in range(period):
            tails[k] = (power - 1) % modulus
            power = (power * 2) % modulus
        assert power == first
        for _ in range(digits):
            valid |= tails % base == 0
            tails //= base
    return valid


def audit_large():
    """Second exhaustive implementation, using Python integers and different lookup tests."""
    import numpy as np
    limit = 10**22
    assert all(direct_witness(k) for k in range(5, 1024) if gcd(k, 6) == 1)
    assert 2**1023 > 2**(15*40) * 3**40
    classes, stride = surviving_classes(max_depth=40)
    assert len(classes) == 219118
    periods = [(5, 9), (7, 7), (11, 5), (13, 5), (17, 4), (19, 4), (23, 4)]
    tables = [direct_lookup(q, depth) for q, depth in periods]
    whole, remainder = divmod(limit, stride)
    offsets = np.arange(whole + 1, dtype=np.uint64)
    count = direct = 0
    for start in range(0, len(classes), 256):
        block = np.array(classes[start:start+256], dtype=np.uint64)
        rs = np.repeat(block, len(offsets))
        js = np.tile(offsets, len(block))
        keep = ((js < whole) | (rs <= remainder)) & ((js != 0) | (rs >= 1024))
        rs, js = rs[keep], js[keep]
        count += len(rs)
        for table in tables:
            p = len(table)
            small_indices = (rs % p + js * (stride % p)) % p
            keep = ~table[small_indices]
            rs, js = rs[keep], js[keep]
        direct += len(rs)
        for r, j in zip(rs.tolist(), js.tolist()):
            k = r + j * stride
            assert 1024 <= k <= limit and direct_witness(k), k
    assert count == 270345283
    print(f"Independent check through {limit:,} passed: {count:,} exponents after lifting, "
          f"{direct:,} arbitrary-precision tail checks.", flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["--audit-large"]:
        audit_large()
    elif not sys.argv[1:]:
        main()
    else:
        raise SystemExit("use --audit-large or no arguments")
