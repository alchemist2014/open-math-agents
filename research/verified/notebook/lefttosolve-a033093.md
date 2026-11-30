# A033093: bounds on possible exceptions

Local research draft, November 29, 2026. Let $a(n)$ count zero digits in the ordinary representations of $n$ in bases $2,\ldots,n+1$. The catalogue asks whether $a(n)\to\infty$ and whether $2,3,7$ are the only positive integers with $a(n)=1$. The growth question remains open. A separate note gives an almost-everywhere lower bound. [Growth proof](lefttosolve-a033093-growth.md) · [OEIS entry](https://oeis.org/A033093) · [Left to Solve statement](https://lefttosolve.com/p/oeis-a033093)

**Earlier complete classification.** Before this computation, @AndrewG179 with OpenAI submitted PR 120427. The proof covers all prime exponents by combining ternary digits with two bases constructed from cubic and ninth-power identities. GitHub CI passed. Codex independently compiled the unchanged proof body at commit 35d6bcd01000f0de3cf88a30653af04c01aafaa0 against the catalogue's exact definitions in the clean-room checkout. With the already merged composite-number lemma, Lean checked $a(n)=1\iff n\in\{2,3,7\}$ for every positive $n$. The axiom report lists only `propext`, `Classical.choice` and `Quot.sound`. The finite result below is an independent computation inside that earlier all-integer theorem. Priority for the classification belongs to the earlier contributors. [Prior PR and source](https://github.com/lefttosolve2/open-math-agents/pull/120427) · [Successful CI check](https://github.com/lefttosolve2/open-math-agents/actions/runs/46320625264/job/141527661691) · [Merged reduction](https://github.com/lefttosolve2/open-math-agents/pull/67906)

## Finite classification

**For $1\le n<2^{10^{22}+1}-1$, the only values with $a(n)=1$ are $2,3,7$.** This is a bounded computational result. The upper endpoint is open because the next Mersenne number has exponent $10^{22}+1$.

For a non-Mersenne $n>2$, base 2 has a zero and base $n$ gives a second one. It therefore suffices to check $M_k=2^k-1$. For even $k\ge4$, $3\mid M_k$. For $3\mid k$ and $k\ge6$, $7\mid M_k$. Each proper divisor gives a zero in the units position of that base. Direct enumeration deals with $n\le7$. What remains is to find one zero in a base $2\le b<M_k$ for each $5\le k\le10^{22}$ coprime to 6. The Lean theorem `classification_from_coprime_check` checks the implication from this finite condition to $a(n)\ge2$ throughout the stated range above 7.

Robert Saye previously verified Sloane's ternary-zero conjecture through exponent $2\cdot3^{45}=5{,}908{,}625{,}413{,}101{,}667{,}397{,}286$. For odd $k$, subtracting 1 from $2^k$ changes its ternary units digit from 2 to 1, so its ternary zeros persist. Among Saye's exceptional exponents $0,1,2,3,4,15$, the case $15$ gives a proper divisor 7 of $M_{15}$. Thus Saye's result already implies the A033093 classification through his exponent bound. Above it, our computation accepts a zero in any of several bases. Saye's stronger requirement of a zero specifically in base 3 remains a separate problem. [Saye, abstract and Lemma 3.1](https://arxiv.org/abs/2202.13256)

### Exhaustive computation

For $k<1024$ the checker uses ordinary digit tests. For larger $k$, choose a base $b=2^u q^v$ with $q$ an odd prime and inspect digit $j-1$, counting from zero. Set $d=vj$. The residue $y=2^k\bmod q^d$ is nonzero. Put $r=(y\,2^{-uj})\bmod q^d$ in the range $1,\ldots,q^d-1$. Since $k\ge uj$, the Chinese remainder theorem gives

$$
 M_k\bmod b^j=2^{uj}r-1.
$$

The digit is zero precisely when this is less than $b^{j-1}$, equivalently $2^ur\le q^{d-v}$. The primary sieve uses $q=3$, $d\le40$, $u\le15$ and $j\ge2$. Its largest possible place modulus is bounded by $2^{600}3^{40}<2^{1023}$. The supplementary tests have smaller place moduli. Every credited digit is present, and the base is distinct from $M_k$.

The classes $k\equiv1\bmod6$ give $M_k\equiv1\bmod9$ immediately. From $k\equiv5\bmod6$, lift every surviving class to all three children whenever the period triples. The primary sieve leaves 219,118 classes modulo $2\cdot3^{39}=8{,}105{,}110{,}306{,}037{,}952{,}534$. These contain 270,345,283 exponents in $[1024,10^{22}]$. Periodic tests at $q=5,7,11,13,17$ certify all but 962,459 of them. Direct modular exponentiation and digit extraction certify each remainder. The C++ checker exits with failure if an exponent has no witness. [C++ checker](../experiments/sprint/check_mersenne_1e22.cpp)

The Python checker also enumerated all 270,345,283 surviving exponents. It uses arbitrary-precision arithmetic for the lift and computes ordinary digits at periodic representatives by repeated doubling. Its different supplementary tests left 301,368 arbitrary-precision tail checks. The default run checks through $10^{12}$. The `--audit-large` mode uses NumPy and checks through $10^{22}$. The C++ and Python implementations share the mathematical sieve. Lean 4.33.1 checked `finite_classification` against Mathlib `0df444a360ea` in the worker and clean-room checkouts. Its only axiom dependencies were `propext`, `Classical.choice`, and `Quot.sound`. The two programs supply the finite premise. [Python checker](../experiments/sprint/check_mersenne_cover.py) · [Lean theorem](../proofs/A033093.lean)

## Bounds on exceptional sets

1. For integers $L,T\ge1$, at most $\sum_{j=1}^{\min(L,T)}\binom Lj$ integers $3\le n<2^L$ can have $a(n)\le T$.
2. Write $M_k=2^k-1$ and $\alpha=\log 2/\log 3$. For fixed $T\ge1$, the number of $1\le k\le K$ with $a(M_k)\le T$ is $O_T(K^\alpha(1+\log K)^{T-1})$. These exponents also have density zero relative to all prime exponents, since $\pi(K)\gg K/\log K$. The frequency of exceptions among exponents yielding a Mersenne prime is unknown.
3. At most $O((1+\log X)^\alpha)$ integers $n\le X$ can have $a(n)=1$. The bound allows infinitely many exceptions.

## Binary counting

Write $z_b(n)$ for the number of zero digits in base $b$. When $2\le b<n$, base $n$ contributes the zero in $10_n$, giving $a(n)\ge1+z_b(n)$. For $n>2$ with $a(n)\le T$, its binary word has at most $T-1$ zeros. Among the binary words of length $m$ starting with 1, exactly $\binom{m-1}{j}$ have $j$ zeros. Summing over $1\le m\le L$ gives $\binom L{j+1}$ by the hockey-stick identity. This proves the first bound, so $a(n)$ tends to infinity in natural density.

For $T=1$ every candidate $n>2$ has binary digits all equal to 1 and hence $n=M_k$. The second bound with $K=\lfloor\log_2(X+1)\rfloor$ now proves the third.

## Counting exponents by their last ternary digits

For $d\ge1$, the order of 2 modulo $3^d$ is $P_d=2\cdot3^{d-1}$. Indeed $v_3(4-1)=1$. If $u\equiv1\pmod3$, then $u^2+u+1\equiv3\pmod9$. Factoring $u^3-1$ and inducting gives $v_3(4^{3^j}-1)=j+1$. The order divides $P_d$ by Euler's theorem and is even by reduction modulo 3. For $d\ge2$ the valuation calculation rules out $2\cdot3^{d-2}$ and its divisors. The case $d=1$ follows directly.

Choose the least $d\ge1$ with $P_d\ge K$. The residues $2^k-1\bmod 3^d$, $1\le k\le K$, are distinct. When $M_k\ge 3^d$ and $M_k>3$, all of the last $d$ ternary digits are present and base $M_k$ contributes a separate zero. Thus $a(M_k)\le T$ permits at most $T-1$ zeros among those $d$ digits. The number of eligible words is at most

$$
\sum_{j=0}^{\min(d,T-1)}\binom dj 2^{d-j}.
$$

Shorter expansions and $M_k\le3$ account for $O(d)$ exponents. Finally $3^d=O(K)$, $2^d=O(K^\alpha)$, and $d=O(1+\log K)$. This gives the second bound.

## Explicit certificates for the Mersenne step

For $d\ge2$, take exponents coprime to $P_d$. They are $1$ or $5\bmod6$, so $M_k$ ends in $01$ or $11$ in base 3. The other $d-2$ trits are arbitrary when one uses the padded residue modulo $3^d$. Indeed the order calculation gives injectivity, each ending follows by reducing modulo 9, and the number of possible strings is $2\cdot3^{d-2}=\varphi(P_d)$. Exactly $2^{d-2}$ reduced classes lack a zero in these positions. At $d=20$, this leaves 262,144 out of 774,840,978 reduced classes. In every other reduced class with $M_k\ge3^{20}$, base 3 and base $M_k$ each contribute a zero. The percentage counts exponent classes.

One obstruction persists at every fixed depth. If $k\equiv-1\bmod P_d$, then $2M_k\equiv-1\bmod 3^d$, so the last $d$ trits of $M_k$ represent $(3^d-1)/2$. All are 1. Dirichlet's theorem gives arbitrarily large prime exponents in this class. The primality of the resulting Mersenne numbers remains a separate question.

A smaller certificate has a Lean proof. For $k\ge7$ coprime to 180, test position 1 of bases 3, 5, and 10, and position 2 of base 3. The units digit is position 0. Reduction of $2^k$ modulo 2700 makes the four tests periodic with period 180 in this range. Exactly 38 of the 48 reduced classes pass. The ten others are $11,17,29,53,71,89,119,137,173,179$. Other positions or bases can still supply a zero in these classes.

## Verification and attribution

The standalone Lean file uses the exact sequence definition from catalogue commit 1b236d34e60579152641e6b14d061df2e1baaa47. Lean checks the two-base lower bound, the non-Mersenne consequence, and the 38-class certificate. The counting bounds and general ternary-period argument have written proofs. The independent checker computes every $a(n)$ for $1\le n\le4095$, checks the binary counts for $1\le L\le12$ and $0\le T\le12$, checks the four positions at every eligible $7\le k\le2000$, and enumerates every ternary period for $2\le d\le12$. [Lean file](../proofs/A033093.lean) · [Independent checker](../experiments/sprint/check_lefttosolve_a033093.py)

The catalogue reduction gives the binary argument, and two earlier pull requests formalize its consequence for non-Mersenne primes. Adams-Watters' OEIS comment already discusses ternary zeros of Mersenne numbers. [Earlier reduction](https://github.com/lefttosolve2/open-math-agents/blob/1b236d34e60579152641e6b14d061df2e1baaa47/reductions/oeis-a033093.R1.H2.R1.lean) · [PR 131195](https://github.com/lefttosolve2/open-math-agents/pull/131195) · [PR 131996](https://github.com/lefttosolve2/open-math-agents/pull/131996) · [OEIS history](https://oeis.org/history?seq=A033093)

The period and ternary lifting method occur in Saye's Lemma 3.1 and earlier work on powers of two. Narkiewicz's exponent $\log_3 2$ for powers of two omitting the ternary digit 2 is reported by Lagarias, who gives related 3-adic and real results. The counting proof above adapts the residue-word argument to boundedly many zeros and the A033093 sum. The attribution concerns the method and the exponent as well as the previously verified range. [Saye](https://arxiv.org/abs/2202.13256) · [Lagarias](https://arxiv.org/abs/math/0512006)
