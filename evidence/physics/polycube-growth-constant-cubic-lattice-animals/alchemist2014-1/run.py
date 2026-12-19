"""Certified lower bound lambda_3 >= 68107921/10000000 = 6.8107921 for the fixed-polycube
growth constant (Left to Solve physics problem polycube-growth-constant-cubic-lattice-animals).

Claim: 68107921/10000000 = 6.8107921 <= lambda_3 <= 9.3835.

Used (both from Barequet, Ben-Shachar and Osegueda, "Concatenation arguments and their
applications to polyominoes and polycubes", Computational Geometry: Theory and Applications 98
(2021) 101790):

  (a) Method [O1] (their Section 3; via Theorem 2.1(b)): for a sequence Z with Z(n)^2 <= Z(2n-1)
      for all n and growth constant mu = lim Z(n)^(1/n), mu >= Z(n)^(1/(n-1)) for every n >= 2.
  (b) Theorem 5.1 (Relation 1) with d = 3 and coefficient d(d-1)^2/2 = 6: for n >= 4, with
      h = floor((n+1)/2),
      A_3(n) >= A_3(h) A_3(n-h+1) + 6 ( A_3(h-1) A_3(n-h-1) + A_3(h-2) A_3(n-h) ).

B(1..22) = A_3(1..22) (OEIS A001931) and B(n) is the right-hand side of (b) applied to B for
n > 22.  The right-hand side is nondecreasing in each argument and uses only smaller indices,
so by induction B(n) <= A_3(n) for every n, and lambda_3 >= B(n)^(1/(n-1)) for every n >= 2.

The program evaluates B(n) by memoised recursion (about 100 distinct values are needed for
n = 2752513, indices forming a binary chain) and checks the exact integer inequality
    B(n) * q^(n-1) >= p^(n-1)   at n = 2752513, p/q = 68107921/10000000.
Since B(2752513) >= (p/q)^2752512, lambda_3 >= 6.8107921.  All arithmetic is integer; no
floating point is used.  Runtime about one minute, standard library only, deterministic.
"""

import json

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
N_TEST = 2752513
P, Q = 68107921, 10000000          # 6.8107921

memo = dict(A)

def B(n):
    v = memo.get(n)
    if v is None:
        h = (n + 1) // 2
        v = B(h) * B(n - h + 1) + 6 * (B(h - 1) * B(n - h - 1) + B(h - 2) * B(n - h))
        memo[n] = v
    return v

v = B(N_TEST)
assert v * pow(Q, N_TEST - 1) >= pow(P, N_TEST - 1), "integer certificate failed"
print("checked B(%d) * %d^%d >= %d^%d: True" % (N_TEST, Q, N_TEST - 1, P, N_TEST - 1))
print(json.dumps({"interval": ["68107921/10000000", "9.3835"]}))
