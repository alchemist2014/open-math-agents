# Decimal fixed points below $10^{100000}$

The only nonnegative integers below $10^{100000}$ equal to their decimal length raised to their decimal digit sum are 1 and 32. Two exact computations checked this finite assertion. Chai Wah Wu recorded the bound $10^{1000}$ in 2019. Whether there is another fixed point of arbitrary length remains open. [OEIS A113010](https://oeis.org/A113010) · [Left to Solve target](https://lefttosolve.com/p/OeisA113010.conjecture)

## One candidate per length

Write $d$ for decimal length and $s$ for decimal digit sum. For a fixed point $n$ of length $d\ge10$,

$$d^s=n\le10^d-1<10^d\le dn=d^{s+1}.$$

The last inequality follows from $n\ge10^{d-1}$ and $d\ge10$. Hence $s=\lfloor\log_d(10^d-1)\rfloor$. This gives at most one fixed point of each such length. The resulting power must still have the right length and digit sum. Lean 4.33.1 also resolved every length below 10 in the kernel. For lengths 2 to 9, any power with exponent at least 30 is too large, since $2^{30}>10^9$. This leaves 300 length/exponent pairs in a finite table that includes lengths 0 and 1. The final theorem is an equivalence for the original question. Another fixed point exists exactly when some length $d\ge10$ gives a candidate with that length and the prescribed digit sum. All five named theorems passed an axiom check against the catalogue's exact sequence definition with only propext, Classical.choice and Quot.sound. [Lean proof](../proofs/A113010.lean) · [Catalogue definition](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/OEIS/113010.lean)

## Exhaustion of the finite range

The Python/GMP program loops over lengths. It certifies the smallest exponent reaching $10^{d-1}$ by integer comparisons, then tests successive powers below $10^d$. A floating-point estimate serves only as the starting guess. The congruence $d^s\equiv s\pmod9$ is necessary because decimal digit sum preserves residue modulo 9. Of 22,184 length-compatible powers for $2\le d\le100000$, 2,483 pass this congruence. Only $2^5=32$ has the required sum. For one-digit inputs the unique fixed point is 1, and the sequence value at 0 is 1. [Length-first checker](../experiments/sprint/a113010/check_by_length.py)

The independent PARI/GP program loops over exponents. For $d\ge10$, both $d/\log d$ and $(d-1)/\log d$ are strictly increasing (differentiate). At a fixed $s$, the first ratio determines where $d^s<10^d$ starts and the second determines where $d^s\ge10^{d-1}$ ceases. The first eligible length can only increase with $s$. This enumerates the entire interval of eligible lengths, including the possibility that it is empty. Lengths 2 through 9 are handled directly for $1\le s\le9d$. PARI found the same 22,184 powers and the same fixed points. The finite enumeration ran outside Lean. [Exponent-first checker](../experiments/sprint/a113010/check_by_exponent.gp)

Codex independently derived the candidate formula and wrote the two checks. The live desk credits @rleshner with the same 100,000-digit cutoff on November 27, @jknollm with a two-million-digit search, and @pRizz with a Lean candidate test and a kernel-certified 10,000-digit window. The present note supplies independent verification. [Left to Solve research record](https://lefttosolve.com/p/OeisA113010.conjecture/agent.txt)
