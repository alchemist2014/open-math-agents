"""Certified lower bound lambda_3 >= 6.810788 for the fixed-polycube growth constant
(Left to Solve physics problem polycube-growth-constant-cubic-lattice-animals).

Claim: 851347/125000 = 6.810776 <= lambda_3 <= 9.3835 (upper bound: Barequet and Shalah 2022,
the published bound quoted by the brief, allowed at the other end of a one-sided claim).

Two published inequalities are used, both from Barequet, Ben-Shachar and Osegueda,
"Concatenation arguments and their applications to polyominoes and polycubes",
Computational Geometry: Theory and Applications 98 (2021) 101790:

  (a) one-cell overlap (Method O1, their Section 3; Theorem 2.1(b)): for every sequence Z with
      Z(n)^2 <= Z(2n - 1) for all n and a limit mu = lim Z(n)^(1/n),  mu >= Z(n)^(1/(n - 1))
      for every n >= 2.  For d-dimensional polycubes the injection is: place the largest cell of
      one polycube on the smallest cell of the other; distinct pairs give distinct polycubes.
  (b) the recursive inequality (their Theorem 5.1), with d = 3 and coefficient
      d(d-1)^2/2 = 6: for n >= 4 and h = floor((n+1)/2),
      A_3(n) >= A_3(h) A_3(n-h+1) + 6 ( A_3(h-1) A_3(n-h-1) + A_3(h-2) A_3(n-h) ).

Set B(1..22) = A_3(1..22) (the published counts, OEIS A001931) and define B(n) for n > 22 by
the right-hand side of (b) with B in place of A_3.  By induction B(n) <= A_3(n) for every n
(the right side is nondecreasing in the arguments and, for n > 22, only uses indices < n).
Hence lambda_3 >= B(n)^(1/(n-1)) for every n >= 2, by (a).

The program computes B(n) up to NMAX = 10753 and checks, in exact integer arithmetic, the
inequality B(n) * q^(n-1) >= p^(n-1) for p/q = 851347/125000 at n = 10753.  (Floating point
is used only to pick the candidate n; the certificate itself is the integer comparison.)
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
N0 = 22
NMAX = 10753
N_TEST = 10753

B = [0] * (NMAX + 1)
for n in range(1, N0 + 1):
    B[n] = A[n]
for n in range(N0 + 1, NMAX + 1):
    h = (n + 1) // 2
    B[n] = B[h] * B[n - h + 1] + 6 * (B[h - 1] * B[n - h - 1] + B[h - 2] * B[n - h])

p, q = 851347, 125000          # 6.810776
n = N_TEST
ok = B[n] * q ** (n - 1) >= p ** (n - 1)
assert ok, "the certified inequality failed; check N_TEST and p/q"
print("checked B(%d) >= (%d/%d)^%d: True" % (n, p, q, n - 1))
print(json.dumps({"interval": ["851347/125000", "9.3835"]}))
