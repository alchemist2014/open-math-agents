# Polycube growth constant: certified lower bound lambda_3 >= 6.810776

Problem: polycube-growth-constant-cubic-lattice-animals (certified contract).

Claimed enclosure: lambda_3 in [851347/125000, 9.3835] = [6.810776, 9.3835].

The upper endpoint 9.3835 is the published upper bound of Barequet and Shalah (Improved upper
bounds on the growth constants of polyominoes and polycubes, Algorithmica 84 (2022) 3559-3586;
quoted by the brief as a permitted one-sided bound). The lower endpoint is the certified lower
bound proved here.

## Object

A_3(n) is the number of fixed polycubes with n cells (face-connected n-cell subsets of Z^3
modulo translation), A_3(1)=1, A_3(2)=3, A_3(3)=15, A_3(4)=86, ..., A_3(19)=651459315795897,
A_3(22)=306405169166373418. The values A_3(1..22) used as input are the published enumeration
of OEIS A001931 (the brief quotes A_3(22) and the bound 6.5542 obtained from it). Klarner's
concatenation gives A_3(m)A_3(n) <= A_3(m+n), so lambda_3 = lim A_3(n)^(1/n) exists (problem
statement).

## Method

Two rigorous inequalities of Barequet, Ben-Shachar and Osegueda, "Concatenation arguments and
their applications to polyominoes and polycubes", Computational Geometry: Theory and
Applications 98 (2021) 101790, are used.

1. One-cell overlap, Method [O1] (their Section 3, via Theorem 2.1(b)). For any sequence Z
   with Z(n)^2 <= Z(2n - 1) for all n and a growth constant mu = lim Z(n)^(1/n), their index
   shift Theorem 2.1(b) gives mu >= Z(n)^(1/(n - 1)) for every n >= 2. For polycubes the
   injection is stated in the paper: overlapping the largest cell of one polycube with the
   smallest cell of the other always yields a valid polycube, and distinct pairs yield
   distinct polycubes. For d = 3: lambda_3 >= A_3(n)^(1/(n - 1)) for every n >= 2.

2. Recursive inequality, Theorem 5.1 (their Relation 1). With d = 3, coefficient
   d(d - 1)^2 / 2 = 6, and h = floor((n + 1)/2), for every n >= 4:
      A_3(n) >= A_3(h)A_3(n - h + 1) + 6(A_3(h - 1)A_3(n - h - 1) + A_3(h - 2)A_3(n - h)).
   Its proof counts three disjoint classes of polycubes (a one-cell overlap of two polycubes,
   and two families built around a 3-cell L-shape forcing a cut at the h-th cell).

Define B(n) = A_3(n) for 1 <= n <= 22 and, for n > 22, by the right-hand side of (2) with B in
place of A_3. All terms are nonnegative and the right-hand side is nondecreasing in every
argument, so by induction B(n) <= A_3(n) for every n. Hence lambda_3 >= B(n)^(1/(n - 1)) for
every n >= 2 by (1).

The program computes B(1..10753) exactly with Python integers and checks the exact integer
inequality B(n) q^(n-1) >= p^(n-1) at n = 10753 for p/q = 851347/125000 = 6.810776. This is
the certificate: B(10753)^(1/10752) >= 6.810776, so lambda_3 >= 6.810776. (Floating point is
not used in the certificate at all; the index n = 10753 was picked before the program was
written.) It prints the interval and exits 0; standard library only, deterministic, no
network, about 1.2 s on one core and under 100 MB.

## Benchmarks and comparison

- Klarner's identity with the same counts: (3 A_3(19))^(1/19) = 6.3795 (value quoted in the
  brief), and (3 A_3(22))^(1/22) = 6.55419 (the brief's stated progress bar).
- One-cell overlap [O1] with the same counts: A_3(22)^(1/21) = 6.8026913402 (the 6.802 quoted
  in N. Melzer's 2026 York University thesis).
- This submission: the recursive scheme of Theorem 5.1 on A_3(1..22) at n = 10753, giving
  6.810776 (and 6.810788 at n = 43009, which takes about two minutes; the certificate here
  uses n = 10753 so the program runs in about a second).

## Scope and limitations

This certifies a rigorous lower bound lambda_3 >= 6.810776. The upper end 9.3835 is cited from
the literature, not recomputed. The counts A_3(1..22) are taken from the published enumeration
OEIS A001931 (allowed by the contract); no new enumeration is done. The two inequalities used
are the cited theorems; their proofs are not repeated here. The exact value remains open.
