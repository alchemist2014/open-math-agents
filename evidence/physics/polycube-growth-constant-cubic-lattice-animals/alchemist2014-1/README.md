# Polycube growth constant: certified lower bound lambda_3 >= 6.76172

Problem: polycube-growth-constant-cubic-lattice-animals (certified contract).

Claimed enclosure: lambda_3 in [169043/25000, 9.3835] = [6.76172, 9.3835].

The upper endpoint 9.3835 is the published upper bound of Barequet and Shalah (Improved upper
bounds on the growth constants of polyominoes and polycubes, Algorithmica 84 (2022) 3559-3586;
quoted by the brief as a permitted one-sided bound). The lower endpoint is the certified lower
bound proved here.

## Object

A_3(n) is the number of fixed polycubes with n cells (face-connected n-cell subsets of Z^3 modulo
translation), A_3(1)=1, A_3(2)=3, A_3(3)=15, A_3(4)=86, ..., A_3(19)=651459315795897,
A_3(22)=306405169166373418; A_3(0):=1. The values A_3(1..22) used as input are the published
enumeration of OEIS A001931 (the brief quotes A_3(22) and the bound 6.5542 obtained from it).
Klarner's concatenation gives A_3(m)A_3(n) <= A_3(m+n), so lambda_3 = lim A_3(n)^(1/n) =
sup_n A_3(n)^(1/n) exists (statement of the problem).

## Method: the Rands-Welsh renewal inequality

Define integers c_k by the convolution

    A_3(m) = sum_{k=1..m} c_k A_3(m-k),   m >= 1.

The first values are c_1..c_11 = 1, 2, 10, 55, 333, 2127, 14142, 96861, 678943, 4847167, 35124217
and all c_k >= 0 for k <= 22 (checked). Rands and Welsh (Animals, trees and renewal sequences,
IMA J. Appl. Math. 27 (1981) 1-17; applied to lattice animals in Jensen, Statistics of lattice
animals and polygons, J. Phys. A 33 (2000) L133; Voge and Guttmann, Theoret. Comput. Sci. 307
(2003) 433-453) show by a concatenation argument that c_k >= 0 and that, with
P(z) = sum_{n>=0} A_3(n) z^n and C(z) = sum_{k>=1} c_k z^k, one has

    P(z) = 1 + P(z) C(z),  hence C(z) = 1 - 1/P(z).

The radius of convergence of P is rho = 1/lambda_3. Since P >= 1 on [0, rho), C <= 1 there; C is
nondecreasing with nonnegative coefficients and C(rho) = 1 (if C(rho) < 1 then 1/(1-C) would be
analytic near rho and would extend P beyond its radius of convergence). Therefore any u > 0 with
C(u) >= 1 satisfies u >= rho, i.e. lambda_3 >= 1/u.

The truncation C_N(z) = sum_{k=1..N} c_k z^k is <= C termwise because every c_k is nonnegative,
so C_N(u) >= 1 already gives lambda_3 >= 1/u. For u = q/p (p,q positive integers) this is the
exact integer inequality

    sum_{k=1..22} c_k q^k p^(22-k) >= p^22,

which the program evaluates in Python integers only.

## What the program computes and verifies

run.py hardcodes A_3(1..22), builds c_1..c_22 from the recurrence, verifies that all c_k >= 0 and
that the defining convolution holds for every m <= 22, and runs an exact integer binary search
for the largest six-decimal L = n/1000000 satisfying the integer inequality above. It finds
n = 169043 (L = 6.76172); the next value fails. It prints the interval and exits 0. Exact integer
arithmetic throughout; deterministic; standard library only; runs in well under a second; no
network; one core; 2 GB.

## Benchmarks and comparison

The brief quotes the best previous lower bound as coming from Klarner's identity and A_3(19):
(3 A_3(19))^(1/19) = 6.3795 (Barequet and Shalah 2022). With the published A_3(22) that identity
gives (3 A_3(22))^(1/22) = 6.55419, and a new lower end had to beat 6.5542. The renewal bound
certified here, 6.76172, exceeds both. (The derivation was first validated on the polyhex problem,
where the same code with H(1..35) reproduces Voge and Guttmann's published 4.80491.)

## Scope and limitations

This certifies a rigorous lower bound lambda_3 >= 6.76172; the upper end 9.3835 is cited from the
literature, not recomputed. The counts A_3(1..22) are taken from the published sequence (allowed by
the contract); no new enumeration is done. The exact value remains open.
