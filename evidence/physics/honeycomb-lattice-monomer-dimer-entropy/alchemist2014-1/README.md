# Honeycomb monomer-dimer entropy: certified enclosure [0.581700366251, 0.581700366508]

Problem: honeycomb-lattice-monomer-dimer-entropy (certified contract).
Claimed interval: [581700366251/10^12, 581700366508/10^12] = [0.581700366251, 0.581700366508].

This improves both ends of the published rigorous bound 0.58170036482 <= h_hc <= 0.58170036794
of Abért-Csikvári-Hubai (J. Stat. Phys. 161 (2015) 16, arXiv:1405.6740, Table 1, row hex) and
is consistent with the numerical estimate 0.581700366379569.

## Theorem and method

Abért-Csikvári-Hubai prove (their Theorem 1.1 and Section 3.1) that
    h_hc = (1/2) * integral log(1 + z^2) d rho(z),
where rho is the matching measure of the honeycomb lattice, supported in [-2*sqrt(2),
2*sqrt(2)] (coordination number D = 3). They also note that the moment sequence mu_k of rho
equals the closed-walk moment sequence of the universal cover (the 3-regular tree) and print
mu_0..mu_48 = 1, 0, 3, 0, 15, 0, 87, 0, 543, ... (their p. 15). The program recomputes
mu_0..mu_56 exactly by the rooted self-avoiding walk tree recursion; the first 25 values
(k <= 24, mu_48 included) agree with the printed list.

For w = z^2 in [0, 8] put t = w/4 - 1 in [-1, 1], t = cos(theta). Then
    1 + w = 5 + 4 cos(theta) = |2 + e^{i theta}|^2
so
    1/2 log(1 + w) = log 2 + sum_{n>=1} (-1)^{n+1} T_n(t) / (n 2^n).
Truncating at N = 28: the tail is bounded by sum_{n>28} 1/(n 2^n) <= 1/(29 * 2^28) (exact
rational). Each T_n(w/4 - 1) is a polynomial in w of degree n, so the integral of the
degree <= 56 truncation against rho is an exact rational combination of mu_0..mu_56
(computed in fractions.Fraction). log 2 is enclosed by the 200-term partial sums of
sum_{k>=1} 1/(k 2^k), with the geometric remainder bound 1/((K+1) 2^K).

Hence the program returns a proven enclosure [lo, hi] of h_hc; it asserts
581700366251/10^12 <= lo and hi <= 581700366508/10^12 (verified in the run) and prints the
claimed interval.

## Reproducibility

Pure Python 3 standard library (fractions, json, sys); deterministic; no network. Runtime
about 85 s on one core, under 100 MB, inside the sandbox limit (10 min, 2 GB).

## Limitations

The theorem (ACH) and the moment/tree identity are cited, not reproved. The two truncation
errors (Chebyshev tail 1/(29*2^28) ~ 1.3e-10, log 2 tail ~ 2e-62) are the only approximations;
all other arithmetic is exact. The exact value of h_hc remains open.
