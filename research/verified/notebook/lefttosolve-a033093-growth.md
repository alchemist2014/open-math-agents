# A033093 grows faster than log n for almost every integer

The growth step asks whether the total number $a(n)$ of zero digits of $n$ over bases $2,\ldots,n+1$ tends to infinity along every sequence of integers. The following lower bound holds outside a set of natural density zero. All logarithms are natural. [OEIS A033093](https://oeis.org/A033093) · [Left to Solve growth step](https://lefttosolve.com/p/oeis-a033093.R1.H1)

**Theorem.** For every fixed $\eta>0$,
$$
\lim_{X\to\infty}\frac{1}{X}\#\{n_0\le n\le X:
 a(n)<(1-\eta)\log n\,\log\log\log n\}=0,
$$
where $n_0$ is any sufficiently large fixed integer. In particular $a(n)/\log n$ tends to infinity in natural density.

**Proof.** Take $X$ to be an integer, write $L=\log X$, set $B=\lfloor L^{1/4}\rfloor$ and $M=X/L^2$. For $2\le b\le B$ take $d_b=\lfloor\log M/\log b\rfloor$. Thus $b^{d_b}\le M$. For $M\le n\le X$ every one of these bases is available and the last $d_b$ base-$b$ digits are present. Counting those positions never credits a leading zero from padding a short representation.

Fix a base $b$. A uniformly chosen residue modulo $b^{d_b}$ has independent uniform digits in its padded word of length $d_b$. Its zero count $Z_b$ has mean $\mu_b=d_b/b$ and variance $\mu_b(1-1/b)\le\mu_b$. For $0<\epsilon<1$, Chebyshev's inequality bounds the probability of $Z_b<(1-\epsilon)\mu_b$ by $1/(\epsilon^2\mu_b)$. Among $1,\dots,X$, complete periods have this same bound. The final incomplete period has at most $b^{d_b}$ entries. Therefore the fraction failing the bound in base $b$ is at most
$$
\frac{1}{\epsilon^2\mu_b}+\frac{b^{d_b}}{X}.
$$

Use $\epsilon=1/\log L$. For sufficiently large $X$, $\mu_b\ge L/(2b\log b)$ throughout $2\le b\le B$. A union bound over these bases and the removal of $n<M$ cost at most
$$
O\!\left(\frac{1+B}{L^2}
 +\frac{(\log L)^2B^2\log B}{L}\right)
=O\!\left(\frac{(\log L)^3}{\sqrt L}\right)
$$
of the integers up to $X$. This step needs no independence between different bases.

For every remaining $n$,
$$
\begin{aligned}
a(n)&\ge (1-\epsilon)\sum_{b=2}^{B}d_b/b\\
&\ge (1-\epsilon)\left[(L-2\log L)\sum_{b=2}^{B}\frac1{b\log b}
   -\sum_{b=2}^{B}\frac1b\right].
\end{aligned}
$$
Integral comparison gives $\sum_{b=2}^{B}1/(b\log b)=\log\log B+O(1)=\log\log\log X+O(1)$, and $\sum_{b=2}^{B}1/b=O(\log B)$. The lower bound is $(1-o(1))\log X\,\log\log\log X$. The exceptional fraction tends to zero, and $\log n\,\log\log\log n$ is eventually increasing. This proves the theorem.

**A sharper count at a fixed threshold.** If $T\ge1$ is fixed, then $a(n)\le T$ permits at most $T-1$ binary zeros for $n>2$, since base $n$ contributes another zero. The positive binary words of length $m$ with $j$ zeros number $\binom{m-1}{j}$. Summing over $m\le D$ shows that at most $\sum_{i=1}^{\min(D,T)}\binom Di$ integers $3\le n<2^D$ have $a(n)\le T$. In particular the number of possible exceptions up to $X$ is $O_T((\log X)^T)$. Both bounds allow an infinite exceptional sequence.

## What remains for pointwise divergence

An $m$-bit integer with $r$ zero bits has the form
$$
n=2^m-1-\sum_{i\in S}2^i,\qquad S\subseteq\{0,\ldots,m-2\},\quad |S|=r.
$$
Pointwise divergence is equivalent to uniform divergence as $m\to\infty$ in each such family, for every **fixed** $r\ge0$. Necessity follows from $n\ge2^{m-1}$. Conversely, fix the target $T$. Inputs with $r\ge T$ already contribute $T$ zeros in base 2. For $r<T$, take the maximum of the finitely many family thresholds. The $r=0$ problem asks whether $a(2^m-1)$ tends to infinity, a stronger claim than the earlier classification of the value 1. A repository-format draft separates this Mersenne family from the positive fixed-$r$ families. [Draft reduction](../experiments/sprint/lefttosolve-a033093/reductions/oeis-a033093.R1.H1.R1.lean)

**Status and scope.** The density and quantitative bounds have written proofs. The finite checker enumerates digit words to validate the counting identities and computes every $a(n)$ through 4095. Finite computation cannot certify a limiting density. Codex derived the estimates in this local session from the catalogue definition. The earlier binary observation belongs to the OEIS discussion. The separate classification of $a(n)=1$ has an earlier all-integer proof by @AndrewG179 with OpenAI. [Finite checker](../experiments/sprint/check_lefttosolve_a033093.py) · [Earlier classification PR](https://github.com/lefttosolve2/open-math-agents/pull/120427)

The draft reduction passed the Left to Solve file linter. Its theorem body also compiled in the isolated Lean 4.33.1 checkout against the exact parent and sequence definitions, with only the standard axioms. The independent computation exhaustively checked the digit means and variances for all 120 pairs $2\le b\le24$, $d\ge1$, $b^d\le131072$. A targeted literature and repository search found no earlier statement of the aggregate density bound in the sources searched. Priority remains unestablished.
