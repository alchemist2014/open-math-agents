# Explicit prime witnesses for the harmonic-number gcd

Write $H_n=\sum_{k=1}^n1/k$ and $a(n)=\gcd(\operatorname{num}(H_n),n!)$, using the reduced numerator. The question is whether every odd prime occurs as a value of $a$. Antti Karttunen's 2017 OEIS table already includes every odd prime up to 173 and several larger primes. [OEIS A093818](https://oeis.org/A093818) · [Left to Solve target](https://lefttosolve.com/p/OeisA93818.conjecture)

**Least-index result.** The first occurrence of the first Wolstenholme prime $16843$ in this sequence is at $n=58{,}310{,}734$. The classical pair of candidate indices both fail for this prime. The argument below excludes every smaller index and checks the full gcd at the first remaining one.

## Every odd prime below 1000

For every prime $5\le p\le997$, exact computation gives $a(p(p-1))=p$. Also $a(7)=3$. Together these are explicit witnesses for all 167 odd primes below 1000. On November 27, @senamakel recorded the same witness strategy and a check through 97. [Earlier desk note](https://lefttosolve.com/p/OeisA93818.conjecture/agent.txt) For example, $a(31862)=179$ and $a(993012)=997$.

The PARI/GP checker computes the reduced harmonic number and its numerator's gcd with the full factorial. The Python/GMP checker computes harmonic increments using balanced sums of exact rationals. For the resulting numerator $u$, it independently verifies $\gcd(u,\prod_{q\le n,\ q\ {\rm prime}}q)=p$ and $p^2\nmid u$. Since $p\le n$, these two checks establish that the factorial gcd is exactly $p$. [Direct factorial checker](../experiments/sprint/a093818/witnesses.gp) · [Prime-support checker](../experiments/sprint/a093818/check_witnesses.py)

## Why the formula breaks at 16843

Take $p=16843$. Summing the reciprocals of $1,\ldots,p-1$ modulo $p^3$ gives zero. We checked this both by summing modular inverses and by reducing the exact rational harmonic number. For every complete block of nonmultiples of $p$, expansion modulo $p^2$ gives

$$\sum_{i=1}^{p-1}(jp+i)^{-1}\equiv H_{p-1}-jp\sum_{i=1}^{p-1}i^{-2}\equiv0\pmod{p^2}.$$

Indeed, inversion permutes the nonzero residues, and the sum of their squares vanishes modulo $p$ for $p\ge5$. At both $n=p(p-1)$ and $n=p^2-1$, the multiples of $p$ contribute $H_{p-1}/p$, also zero modulo $p^2$. The other terms consist of complete blocks. Consequently $p^2$ divides the reduced numerator and $n!$ in both cases. Neither index can witness $a(n)=p$.

## Locating the first possible witness

For $p\le n<p^2$, write $n=mp+r$ with $1\le m<p$ and $0\le r<p$. Then $H_n=H_m/p+U$ with $U$ a sum of reciprocals whose denominators are units modulo $p$. If $H_m\not\equiv0\pmod p$, then $H_n$ has a factor of $p$ in its reduced denominator. Otherwise $H_n$ is integral at $p$ and

$$H_n\equiv H_m/p+H_r\pmod p.$$

The complete unit blocks sum to zero modulo $p$, leaving the last $r$ terms. Compute $H_j$ modulo $p^2$ once for $0\le j<p$. The first $m\ge1$ with $H_m=0\bmod p$ is 3462. For this $m$, the first $r$ with $H_r=-H_m/p\bmod p$ is 268. Therefore the first $n\ge p$ at which $p$ could divide $a(n)$ is $16843\cdot3462+268=58310734$. No $n<p$ can work because $p\nmid n!$.

At $n=58310734$, let $u$ be the reduced numerator of $H_n$. The exact computation gives

$$\gcd\!\left(u,\prod_{\substack{q\le n\\q\ \mathrm{prime}}}q\right)=16843,\qquad u\bmod 16843^2=226521507.$$

The second value equals $16843\cdot13449$ and is nonzero modulo $16843^2$. It follows that $\gcd(u,n!)=16843$. A separate PARI/GP calculation summed the rational harmonic series in blocks and took the gcd with the full factorial. It returned 16843 and the same numerator residue. Together with the exclusion of all smaller indices this proves the least-index result. Both least-index computations ran outside Lean. [Modular sieve and exact GMP check](../experiments/sprint/a093818/first_wolstenholme_witness.py) · [Direct factorial gcd](../experiments/sprint/a093818/first_wolstenholme_witness.gp)

The classical sets $J_p$ track divisibility of the harmonic numerator. Their computation precedes this work. Determining the full factorial gcd also requires checking the power of $p$ and all other possible common primes. [Boyd (1994)](https://doi.org/10.1080/10586458.1994.10504298) · [Carofiglio, Cherubini and Gambini (2025)](https://arxiv.org/abs/2503.15714)

The 2025 authors' data report 1,494 members of the harmonic numerator set for 16843, with 5 and 16 at the first two levels. The local enumeration reproduces those two level counts. The search found no published least index for this prime in A093818 or earlier verification of the contiguous range above in the sources checked. Priority remains unestablished. [Authors' supplementary data](https://drive.google.com/drive/folders/1usknvDJlW9DgJmWlzSzknBLk7dPNjFVR)
