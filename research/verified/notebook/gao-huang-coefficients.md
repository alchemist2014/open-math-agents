# Ordinary coefficients of the Gao-Huang coin-walk polynomials

Gao and Huang ask about the polynomial coefficients in Remarks 4.3 and 7.2. Their Corollary 6.2 identifies the $k=0$ coefficients through a power of the secant. Their Theorem 4.2 already evaluates the counts for general $k$ by a spectral sum. Here the ordinary coefficients for all $k$ count labelled objects. [Gao and Huang, *Alternating Sums in Compositions*](https://arxiv.org/abs/2611.01919)

## Coefficient theorem

Let $m\ge k\ge0$, $q=\lfloor(m-k)/2\rfloor$, and $s=m-2q$. Thus $s=k$ or $k+1$. Use the source's falling factorial normalization $c_{m,k}(n)=(n-1)_{\underline k}\,d_{m,k}(n)$. A walk starts with $n-1$ unflipped coins. At each labelled step it can flip one coin or idle. The endpoint statistic is the number of coins flipped an odd number of times, as in the proof of the source's Proposition 7.1.

For $0\le j\le q$ the coefficient is
$$
 [n^j]d_{m,k}(n)
 =(-1)^{q-j}\frac{m!}{k!\,j!}
 [z^m](\tan z)^s(\log\sec z)^j.
$$
Higher coefficients vanish. The absolute value counts partitions of $[m]$ into these components:

- $s$ odd-sized blocks. On each, choose a linear order alternating up, down, up, and so on. If $s=k+1$, distinguish one of these blocks.
- $j$ even-sized blocks. On each, choose a cycle whose list, starting at its smallest label, alternates up and down. Rotations describe the same cycle. Reversal is a different choice whenever it changes the cycle.

The exact degree is $q$ and the leading coefficient is $m!/(k!\,2^q q!)$. For $k\ge1$ every coefficient from the constant term through degree $q$ is nonzero. The polynomial $c_{m,k}$ has degree $k+q$ and the same leading coefficient. Its ordinary coefficients follow by multiplying by $(n-1)\cdots(n-k)$, whose signs alternate in descending degree. All products contributing to a given coefficient have the same sign. For instance $d_{6,2}(n)=45n^2-150n+136$. In particular the 150 counts partitions of six labels into two alternating odd words and one alternating even cycle.

## Proof

Fix the $k$ coins of odd multiplicity. In a word of labelled steps, each such coin receives an odd set of positions, each remaining coin an even set, and idles any set. Multiplying their exponential generating functions and choosing the $k$ coins gives
$$
 \sum_{m\ge0} c_{m,k}(n)\frac{t^m}{m!}
 =\binom{n-1}{k}e^t(\sinh t)^k(\cosh t)^{n-1-k}.
$$
This is the hypercube walk formula with an additional idle choice. The underlying Ehrenfest walk has a classical generating-function treatment. [Goulden and Jackson (1986)](https://doi.org/10.1016/0097-3165(86)90112-3)

Divide by the falling factorial for integers $n>k$. Since $e^t/\cosh t=1+\tanh t$, the resulting series is
$$
 \frac{1}{k!}(\cosh t)^n\big((\tanh t)^k+(\tanh t)^{k+1}\big).
$$
Only the term of parity $m$ contributes to $[t^m]$, so its exponent is $s$. Expand $(\cosh t)^n=\exp(n\log\cosh t)$. This argument is polynomial in $n$ at each fixed degree in $t$, and agreement at all integers $n>k$ proves the polynomial identity. Substitution $t=iz$ gives $\tanh(iz)=i\tan z$ and $\log\cosh(iz)=-\log\sec z$. The resulting sign is $i^{s-m}(-1)^j=(-1)^{q-j}$.

For completeness, let $U(z)$ be the exponential generating function of up-down words of odd length. In any such word of length at least three, the maximum is at an even position. Deleting it leaves two nonempty odd up-down words. Conversely the two words, on an ordered partition of the remaining labels, determine the position of the maximum and the original word. The singleton contributes the constant in $U'=1+U^2$, $U(0)=0$, so $U=\tan z$. In an alternating even cycle, start at its minimum and delete it. The remaining odd word starts with a down step when it has more than one letter. Complementing ranks on the remaining labels gives an up-down word. Thus the even-cycle generating function has derivative $\tan z$ and zero constant, hence equals $\log\sec z$. This cycle enumeration also occurs in the cycle-up-down literature. [Deutsch and Elizalde](https://arxiv.org/abs/0909.5199)

An unordered collection of $s$ odd components and $j$ even components has exponential generating function $U^s(\log\sec)^j/(s!\,j!)$. Distinguishing one odd component when $s=k+1$ changes $1/s!$ to $1/k!$, giving the claimed count. Each odd block needs at least one label and each even block at least two, so $j\le q$. At $j=q$ the blocks have their minimum sizes and give the stated leading coefficient. When $k\ge1$ and $j<q$, all remaining labels can go in one odd block, two at a time. This proves strict positivity of the magnitudes.

When $q\ge1$, the next coefficient also has a closed form. If $L=m!/(k!\,2^q q!)$, then
$$
 [n^{q-1}]d_{m,k}(n)=-L\,q(2s+q-1)/3.
$$
With $q-1$ even blocks, there are exactly two extra labels beyond the minimum sizes. They enlarge either one odd word or one even cycle. Equivalently, use $\tan z=z(1+z^2/3+\cdots)$ and $\log\sec z=(z^2/2)(1+z^2/6+\cdots)$ in the coefficient theorem.

## Verification and attribution

The Lean proof obtains the sign independently from the defining recurrence. Let $W_{m,k}(n)$ be the sum over nonnegative up/down paths from 0 to $k$ in $m$ steps, with each up-step weighted 1 and each down-step from $h+1$ to $h$ weighted $(h+1)(n-h)$. Substituting the two recurrences and their common initial value gives
$$
 d_{m,k}(n)=W_{m,k}(n)+(k+1)W_{m,k+1}(n).
$$
Exactly one endpoint has the correct parity. Every path to that endpoint has $q$ down-steps. Replacing $n$ by $-x$ therefore yields $(-1)^q$ times a polynomial with nonnegative coefficients: the factors after the sign is removed are $(h+1)(x+h)$. This proves the weak coefficient sign for all indices. The component enumeration above supplies strictness in the stated range and the exact magnitudes. [Formal statement](../proofs/GaoHuang.lean)

The theorem `GaoHuang.ordinary_sign` compiled twice in bubblewrap, including a fresh compilation against the separate read-only `verify/cleanroom/fc` checkout (Lean 4.33.1, formal-conjectures `9097e2f9`, Mathlib `0df444a360ea`). The axiom report on both builds was exactly `[propext, Classical.choice, Quot.sound]`. The checked file has SHA-256 `0c4440fad662e0b49b9f60db1a947c003815037a32efed2460d0b1b65eb2fe39`.

The checker compares the defining polynomial recurrence with an exhaustive enumeration of set partitions and alternating component orders, for all 55 pairs $0\le k\le m\le9$. A separate test enumerates all 26,219 individual histories for $1\le n\le5$, $0\le m\le6$, including cases with fewer coins than $k$. [Independent checker](../experiments/sprint/gao_huang/coefficients.py)

Kimi K3.1 Pro supplied the earlier local derivation of the fixed-$k$ generating function, the binomial-basis expansion and leading coefficient. Codex derived the ordinary-coefficient signs and labelled interpretation and wrote the checker. Powers of tangent and secant and their permutation interpretations are established objects. The bounded search located no earlier source explicitly identifying these counts with Gao and Huang's $k\ge1$ coefficients. This is a refinement of a known walk enumeration. and
