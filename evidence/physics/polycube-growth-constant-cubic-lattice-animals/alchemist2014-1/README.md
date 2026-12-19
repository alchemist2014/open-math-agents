# Polycube growth constant: certified lower bound lambda_3 >= 6.8107921

Problem: polycube-growth-constant-cubic-lattice-animals (certified contract).

Claimed enclosure: lambda_3 in [68107921/10000000, 9.3835] = [6.8107921, 9.3835].

The upper endpoint 9.3835 is the published upper bound of Barequet and Shalah (Algorithmica 84
(2022) 3559-3586; quoted in the brief as a permitted one-sided bound). The lower endpoint is
certified by the program.

## Object and method

A_3(n) is the number of fixed polycubes with n cells (OEIS A001931; A_3(1..22) are the published
values, A_3(22) = 306405169166373418). Klarner's concatenation gives A_3(m)A_3(n) <= A_3(m+n),
so lambda_3 = lim A_3(n)^(1/n) exists.

Two inequalities of Barequet, Ben-Shachar and Osegueda (Computational Geometry: Theory and
Applications 98 (2021) 101790) are used:

1. One-cell overlap, Method [O1] (Section 3; Theorem 2.1(b)): for any sequence Z with
   Z(n)^2 <= Z(2n-1) for all n and growth constant mu = lim Z(n)^(1/n), mu >= Z(n)^(1/(n-1)).
   For polycubes the injection is: overlap the largest cell of one polycube with the smallest
   cell of the other (distinct pairs give distinct polycubes). For d = 3:
   lambda_3 >= A_3(n)^(1/(n-1)) for all n >= 2.

2. Recursive inequality, Theorem 5.1 (Relation 1), d = 3, coefficient d(d-1)^2/2 = 6, for
   n >= 4 and h = floor((n+1)/2):
      A_3(n) >= A_3(h)A_3(n-h+1) + 6(A_3(h-1)A_3(n-h-1) + A_3(h-2)A_3(n-h)).

Define B(1..22) = A_3(1..22) and, for n > 22, B(n) = the right-hand side of (2) applied to B.
The right-hand side is nondecreasing in every argument and uses only smaller indices, so by
induction B(n) <= A_3(n) for all n; therefore lambda_3 >= B(n)^(1/(n-1)) for all n >= 2 by (1).

The program evaluates B(2752513) by memoised recursion (about 100 distinct values) and checks
the exact integer inequality B(n) q^(n-1) >= p^(n-1) for p/q = 68107921/10000000 = 6.8107921.
This certifies lambda_3 >= 6.8107921. Pure integer arithmetic; deterministic; standard library
only; about 50 s and under 100 MB on one core; no network.

## Benchmarks

- (3 A_3(22))^(1/22) = 6.55419 (the brief's stated progress bar).
- A_3(22)^(1/21) = 6.8026913402 (Method [O1] alone; the 6.802 quoted in N. Melzer's 2026 York thesis).
- Previous version of this PR: 6.810776 (n = 10753); at n = 43009 the same recursion gives
  6.810788; the observed supremum of B(n)^(1/(n-1)) over n is about 6.810792185 (not proved).

## Scope and limitations

This certifies a rigorous lower bound lambda_3 >= 6.8107921. The upper end 9.3835 is cited, not
recomputed. The counts A_3(1..22) are taken from the published enumeration (OEIS A001931); the
two inequalities are the cited theorems. The exact value remains open.
