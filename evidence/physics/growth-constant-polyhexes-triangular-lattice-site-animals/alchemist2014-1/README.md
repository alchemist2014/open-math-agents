# Polyhex growth constant: certified lower bound lambda_H >= 4.887065

Problem: growth-constant-polyhexes-triangular-lattice-site-animals (certified contract).

Claimed enclosure: lambda_H in [4887065/1000000, 59047/10000] = [4.887065, 5.9047].

The upper endpoint 5.9047 is the refereed upper bound of Voge and Guttmann, "On the number of
hexagonal polyominoes", Theoret. Comput. Sci. 307 (2003) 433-453 (the contract allows a refereed
bound at the other end). The lower endpoint is the new certified lower bound proved here.

## Object

H(n) is the number of fixed polyhexes with n cells (connected n-site sets of the triangular
lattice modulo translation, rotations and reflections distinct); H(1)=1, H(2)=3, H(3)=11,
H(4)=44, H(5)=186, H(6)=814, H(7)=3652, H(8)=16689, and H(0):=1. The values H(1..46) used as
input are the published counts of OEIS A001207 (the b-file; enumeration through n=46 reported
by Guttmann 2009). Klarner's concatenation gives H(m)H(n) <= H(m+n), so
lambda_H = lim H(n)^(1/n) = sup_n H(n)^(1/n) exists (the contract states this).

## Method: the Rands-Welsh renewal inequality

Define integers c_k by the convolution

    H(m) = sum_{k=1..m} c_k H(m-k),   m >= 1.

Equivalently H(m) - sum_{k<m} c_k H(m-k) = c_m. Rands and Welsh (Animals, trees and renewal
sequences, IMA J. Appl. Math. 27 (1981) 1-17; the form used for polyhexes is eq. (10)-(13) of
Voge and Guttmann 2003) show, by a concatenation argument, that c_k >= 0 and that the
generating functions P(z) = sum_{n>=0} H(n) z^n and C(z) = sum_{k>=1} c_k z^k satisfy

    P(z) = 1 + P(z) C(z),   hence   C(z) = 1 - 1/P(z).

The radius of convergence of P is rho = 1/lambda_H, because H(n)^(1/n) tends to lambda_H.
Since P(z) >= 1 for z >= 0, C(z) <= 1 on [0, rho); C is nondecreasing with nonnegative
coefficients, and C(rho) = 1 (if C(rho) < 1 then 1/(1-C) would be analytic in a neighbourhood
of rho and would extend P beyond its radius of convergence). Therefore any u > 0 with
C(u) >= 1 satisfies u >= rho, i.e. lambda_H >= 1/u.

The truncation C_N(z) = sum_{k=1..N} c_k z^k satisfies C_N <= C termwise because every c_k is
nonnegative. Hence C_N(u) >= 1 already gives lambda_H >= 1/u. With u = q/p (p, q positive
integers) the test C_N(q/p) >= 1 is the exact integer inequality
    sum_{k=1..N} c_k q^k p^(N-k) >= p^N,
which involves only Python integers.

## What the program verifies (exact arithmetic only)

run.py hardcodes H(1..46), computes c_1..c_46 by the recurrence (all nonnegative; the first few
are 1, 2, 6, 21, 81, 330, 1398, 6090, 27098, 122596), re-checks the defining convolution for
every m <= 46, and runs an exact binary search (in integers) for the largest six-decimal
L = n/1000000 with the integer inequality above. It finds n = 4887065; the next value
4887066 fails. The program prints the interval and exits 0. No floating-point number is used
in any test; Fraction is used only to carry exact rationals to integers. Deterministic,
standard library only, runs in well under one second, no network, one core, <2 GB.

## Reproduction of the published bound (implementation check)

The same code with N = 35 gives the root 4.804917961794747... of C_35(1/L) = 1, which is the
published lower bound 4.80491 obtained by Voge and Guttmann (2003) from their 35-term series
("the application of the method to our series up to area 35 leads to an improved lower bound
of 4.80491"). The program also prints a passing N = 35 diagnostic. This benchmarks the
recurrence and the inequality against the published calculation.

## Scope and limitations

This certifies a lower bound on lambda_H of 4.887065, improving the published lower bound
4.8049 (Voge and Guttmann 2003). It uses the published enumeration counts H(1..46) as input
(permitted by the contract) and the Rands-Welsh inequality; no new enumeration was done. The
upper end 5.9047 is cited, not recomputed. The exact value of lambda_H remains open. The bound
does not claim more than a rigorous lower endpoint; the interval is a rigorous enclosure.
