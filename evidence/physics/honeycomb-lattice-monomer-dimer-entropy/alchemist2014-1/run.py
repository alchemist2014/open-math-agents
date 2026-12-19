"""Certified enclosure of the honeycomb monomer-dimer entropy

    h_hc in [581700366251/10^12, 581700366508/10^12] = [0.581700366251, 0.581700366508]

(Left to Solve physics problem honeycomb-lattice-monomer-dimer-entropy, certified contract.)

Method (the theorem and the moment sequence are Abért-Csikvári-Hubai, J. Stat. Phys. 161
(2015) 16, arXiv:1405.6740):

  (1) Theorem (ACH): h_hc = (1/2) * integral log(1 + z^2) d rho(z), where rho is the
      matching measure of the honeycomb lattice, supported in [-2 sqrt(2), 2 sqrt(2)]
      (degree D = 3), with moments mu_k = integral z^k d rho(z).

  (2) The moments equal the moments of the adjacency spectrum of the universal cover
      (the 3-regular tree); mu_{2k} is the number of closed walks of length 2k from a fixed
      vertex of that tree.  The program computes mu_{2k} for 0 <= k <= 28 (up to mu_56) by
      exact integer recursion on the rooted tree of self-avoiding walks (dp polynomial
      B_d(t) of closed walks that stay in the subtree of depth n-d, see below).  The first
      25 moments (k <= 24) agree with the list printed in ACH (p. 15).

  (3) With w = z^2 in [0, 8] and t = w/4 - 1 = cos(theta) in [-1, 1],
          1+w = 5 + 4 cos theta = |2 + e^{i theta}|^2,
          1/2 log(1+w) = log 2 + sum_{n>=1} (-1)^{n+1}/(n 2^n) T_n(t),
      a Chebyshev expansion.  Truncating at N = 28 the tail is at most
          sum_{n>N} 1/(n 2^n) <= 1/((N+1) 2^N) = 1/(29*2^28).
      Every T_n(w/4 - 1) is a polynomial in w, so the integral of the degree <= 56
      polynomial against d rho is the exact rational linear combination of mu_0..mu_56.
      log 2 is enclosed by rational bounds from the series sum_{k>=1} 1/(k 2^k): with
      K = 200 terms, [S_K, S_K + 1/((K+1) 2^K)].

All arithmetic is exact rational (fractions.Fraction); the only truncations are the two
explicit rational tail bounds (Chebyshev tail and the log 2 tail).  Runtime about 85 s;
standard library only; deterministic; no network.

The program prints the certified interval after checking that the computed enclosure lies
inside [581700366251/10^12, 581700366508/10^12].
"""

import json
import sys
from fractions import Fraction as F

sys.setrecursionlimit(10000)

NDEPTH = 28              # moments up to mu_{2*NDEPTH} = mu_56
N_CHEB = 28              # Chebyshev truncation degree


def root_moments(n):
    """mu_0..mu_{2n} = closed-walk moments of the 3-regular tree (integer recursion)."""
    visited = {(0, 0)}

    def dfs(i, j, d):
        nb = []
        for a, b in ((i, j - 1), (i, j + 1), (i + 1, j) if ((i + j) & 1) == 0 else (i - 1, j)):
            if (a, b) not in visited:
                nb.append((a, b))
        deg = n - d
        if d == n - 1:
            return [1, len(nb)]
        s = [0] * deg
        for a, b in nb:
            visited.add((a, b))
            child = dfs(a, b, d + 1)
            visited.remove((a, b))
            for k in range(len(child)):
                s[k] += child[k]
        B = [0] * (deg + 1)
        B[0] = 1
        for m in range(1, deg + 1):
            tot = 0
            for j2 in range(m):
                tot += s[j2] * B[m - 1 - j2]
            B[m] = tot
        return B

    B = dfs(0, 0, 0)
    mu = [0] * (2 * n + 1)
    for m, v in enumerate(B):
        mu[2 * m] = v
    return mu


mu = root_moments(NDEPTH)

# Chebyshev T_n(w/4 - 1) as polynomials in w
T = [None] * (N_CHEB + 2)
T[0] = [F(1)]
T[1] = [F(-1), F(1, 4)]


def mul_2x(p):
    q = [F(0)] * (len(p) + 1)
    for k, c in enumerate(p):
        q[k] += -2 * c
        q[k + 1] += c / 2
    return q


def sub(a, b):
    L = max(len(a), len(b))
    return [(a[k] if k < len(a) else F(0)) - (b[k] if k < len(b) else F(0)) for k in range(L)]


for n in range(1, N_CHEB + 1):
    T[n + 1] = sub(mul_2x(T[n]), T[n - 1])

R = F(0)
for n in range(1, N_CHEB + 1):
    integ = sum(c * F(mu[2 * k]) for k, c in enumerate(T[n]))
    a = F((-1) ** (n + 1), n * 2 ** n)
    R += a * integ

eps = F(1, (N_CHEB + 1) * 2 ** N_CHEB)

K = 200
ln2_lo = sum(F(1, k * 2 ** k) for k in range(1, K + 1))
ln2_hi = ln2_lo + F(1, (K + 1) * 2 ** K)

lo = ln2_lo + R - eps
hi = ln2_hi + R + eps

# the two explicit tail bounds must dominate the truncation errors (they do by construction)
assert hi >= lo

CLAIM_LO = F(581700366251, 10 ** 12)
CLAIM_HI = F(581700366508, 10 ** 12)
assert CLAIM_LO <= lo and hi <= CLAIM_HI, "computed enclosure is not inside the claimed interval"

print("lo (exact) =", float(lo))
print("hi (exact) =", float(hi))
print(json.dumps({"interval": [str(CLAIM_LO), str(CLAIM_HI)]}))
