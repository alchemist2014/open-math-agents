"""Certified lower bound for the polyhex growth constant (Left to Solve physics problem
growth-constant-polyhexes-triangular-lattice-site-animals).

Claim: 4887065/1000000 = 4.887065 <= lambda_H, and lambda_H <= 59047/10000 = 5.9047
(the upper end is the refereed bound of Voge and Guttmann 2003, permitted by the contract).

The lower bound is the Rands-Welsh renewal inequality applied to the published fixed-polyhex
counts H(1..46) (OEIS A001207; Guttmann 2009).  Every step below is exact integer arithmetic:
no floating-point value is used or trusted.

Method.  Let H(n) be the number of fixed polyhexes with n cells, H(0) = 1.  Define c_k by
    H(m) = sum_{k=1..m} c_k H(m-k)      (m >= 1).
The Rands-Welsh concatenation argument makes c_k the coefficients of a nonnegative series
C(z) = sum_{k>=1} c_k z^k with  P(z) = 1 + P(z) C(z),  P(z) = sum_{n>=0} H(n) z^n.
The radius of convergence of P is rho = 1/lambda_H, and C(rho) = 1.  Since C is increasing,
any u > 0 with C(u) >= 1 satisfies u >= rho, so lambda_H >= 1/u.  The truncation
C_N(z) = sum_{k=1..N} c_k z^k <= C(z) termwise (all c_k >= 0), hence C_46(u) >= 1 already
proves lambda_H >= 1/u.  Writing u = q/p, the test C_46(q/p) >= 1 is the integer inequality
    sum_{k=1..46} c_k q^k p^(46-k) >= p^46,
which is what this program verifies.
"""

import json
from fractions import Fraction

H = {
    1: 1,
    2: 3,
    3: 11,
    4: 44,
    5: 186,
    6: 814,
    7: 3652,
    8: 16689,
    9: 77359,
    10: 362671,
    11: 1716033,
    12: 8182213,
    13: 39267086,
    14: 189492795,
    15: 918837374,
    16: 4474080844,
    17: 21866153748,
    18: 107217298977,
    19: 527266673134,
    20: 2599804551168,
    21: 12849503756579,
    22: 63646233127758,
    23: 315876691291677,
    24: 1570540515980274,
    25: 7821755377244303,
    26: 39014584984477092,
    27: 194880246951838595,
    28: 974725768600891269,
    29: 4881251640514912341,
    30: 24472502362094874818,
    31: 122826412768568196148,
    32: 617080993446201431307,
    33: 3103152024451536273288,
    34: 15618892303340118758816,
    35: 78679501136505611375745,
    36: 396658618080234793950206,
    37: 2001232317628022658203349,
    38: 10103836183314489605735070,
    39: 51046672861235124190631667,
    40: 258063337786459258279344114,
    41: 1305417245856690662912152269,
    42: 6607298985024639624903163419,
    43: 33460963467529713458350419245,
    44: 169543788582768431534598929547,
    45: 859496482176765849253640160036,
    46: 4359288232974777294574313228655,
}
N = 46

h = [0] * (N + 1)
h[0] = 1
for n in range(1, N + 1):
    h[n] = H[n]

c = [0] * (N + 1)
for m in range(1, N + 1):
    c[m] = h[m] - sum(c[k] * h[m - k] for k in range(1, m))

assert all(c[k] >= 0 for k in range(1, N + 1)), "c_k must be nonnegative"
for m in range(1, N + 1):
    assert h[m] == sum(c[k] * h[m - k] for k in range(1, m + 1)), "recurrence check"


def certified(limit):
    """True when lambda_H >= limit is proved for the positive Fraction limit."""
    p, q = limit.numerator, limit.denominator
    lhs = sum(c[k] * q ** k * p ** (N - k) for k in range(1, N + 1))
    return lhs >= p ** N


scale = 10 ** 6
lo, hi = 4 * scale, 6 * scale
assert certified(Fraction(lo, scale))
assert not certified(Fraction(hi, scale))
while lo + 1 < hi:
    mid = (lo + hi) // 2
    if certified(Fraction(mid, scale)):
        lo = mid
    else:
        hi = mid
lower = Fraction(lo, scale)
upper = Fraction(59047, 10000)   # Voge and Guttmann 2003, 5.9047

# Diagnostic: the same truncation at N = 35 reproduces the published 4.80491.
C35 = sum(c[k] * (10 ** 6) ** k * 4804917 ** (35 - k) for k in range(1, 36))
print("N=35 check at 4.804917 passes:", C35 >= 4804917 ** 35)
print("truncation order:", N, " lower endpoint:", lower)
print(json.dumps({"interval": [str(lower), str(upper)]}))
