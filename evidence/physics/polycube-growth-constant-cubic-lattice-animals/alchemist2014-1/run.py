"""Certified lower bound for the cubic-lattice animal growth constant (Left to Solve physics problem
polycube-growth-constant-cubic-lattice-animals).

Claim: 169043/25000 = 6.76172 <= lambda_3, and lambda_3 <= 9.3835 (the latter is the published
upper bound of Barequet and Shalah 2022 quoted by the problem brief, allowed at the other end).

The lower bound is the Rands-Welsh renewal inequality applied to the published fixed-polycube
counts A_3(1..22) (OEIS A001931).  Every test in this program is exact integer arithmetic.

Method.  Let A_3(n) be the number of fixed polycubes with n cells, A_3(0) = 1.  Define c_k by
    A_3(m) = sum_{k=1..m} c_k A_3(m-k)      (m >= 1).
The Rands-Welsh concatenation argument makes c_k >= 0 the coefficients of C(z) = sum c_k z^k
with  P(z) = 1 + P(z) C(z),  P(z) = sum_{n>=0} A_3(n) z^n.  The radius of convergence of P is
rho = 1/lambda_3 and C(rho) = 1; C is increasing, so C(u) >= 1 implies lambda_3 >= 1/u.  The
truncation C_22 <= C termwise (all c_k >= 0), hence C_22(u) >= 1 already proves lambda_3 >= 1/u.
For u = q/p this is the integer inequality  sum_{k=1..22} c_k q^k p^(22-k) >= p^22.
"""

import json
from fractions import Fraction

A = {
    1: 1,
    2: 3,
    3: 15,
    4: 86,
    5: 534,
    6: 3481,
    7: 23502,
    8: 162913,
    9: 1152870,
    10: 8294738,
    11: 60494549,
    12: 446205905,
    13: 3322769321,
    14: 24946773111,
    15: 188625900446,
    16: 1435074454755,
    17: 10977812452428,
    18: 84384157287999,
    19: 651459315795897,
    20: 5049008190434659,
    21: 39269513463794006,
    22: 306405169166373418,
}
N = 22

h = [0] * (N + 1)
h[0] = 1
for n in range(1, N + 1):
    h[n] = A[n]

c = [0] * (N + 1)
for m in range(1, N + 1):
    c[m] = h[m] - sum(c[k] * h[m - k] for k in range(1, m))

assert all(c[k] >= 0 for k in range(1, N + 1)), "c_k must be nonnegative"
for m in range(1, N + 1):
    assert h[m] == sum(c[k] * h[m - k] for k in range(1, m + 1)), "recurrence check"


def certified(limit):
    p, q = limit.numerator, limit.denominator
    return sum(c[k] * q ** k * p ** (N - k) for k in range(1, N + 1)) >= p ** N


scale = 10 ** 6
lo, hi = 6 * scale, 8 * scale
assert certified(Fraction(lo, scale))
assert not certified(Fraction(hi, scale))
while lo + 1 < hi:
    mid = (lo + hi) // 2
    if certified(Fraction(mid, scale)):
        lo = mid
    else:
        hi = mid
lower = Fraction(lo, scale)
upper = Fraction(93835, 10000)   # 9.3835, Barequet-Shalah 2022 (published upper bound)

# Benchmark: Klarner's identity with A_3(19) gives the published lower bound 6.3795:
# (3*A_3(19))^(1/19) > 63795/10000  <=>  3*A_3(19)*10000^19 > 63795^19.
bench = (3 * A[19]) * 10000 ** 19 > 63795 ** 19
print("Klarner raw bound from A_3(19) exceeds 6.3795:", bench)
print("truncation order:", N, " lower endpoint:", lower)
print(json.dumps({"interval": [str(lower), str(upper)]}))
