# A bijection for Kim's Fibonacci convolution

Kim's first question in §5 asks for a combinatorial map explaining (5.2). This question is distinct from the fixed-minimum generating function in the project's November 29 note. [Kim, §5](https://arxiv.org/html/2611.17371v2#S5)

Write `S(m)` for the nonempty first-order Schreier sets of maximum $m$. These are the finite sets $A$ with $|A|\le\min A$. For $N\ge4$, write $D_N$ for the sets of minimum 2 and maximum $N$ which have at least three elements and can be covered by two Schreier sets. Then there is an explicit bijection

$$
 D_N\longleftrightarrow
 \bigsqcup_{a=1}^{N-3} S(a)\times S(N-1-a).
$$

The excluded set $\{2,N\}$ accounts for the extra 1 in Kim's count.

## The ordinary tiling correspondence

A member $Z\in S(m)$ of size $d+1$ has $d$ elements other than $m$, all at least $d+1$. Subtract $d$ from those elements. The result is a set of $d$ tile positions among $1,\ldots,m-1-d$. Put dominoes at those positions and monomers elsewhere, obtaining a tiling of length $m-1$. Conversely, add the number of dominoes to each domino's tile position and adjoin the maximum $m$. This includes the empty tiling for $Z=\{1\}$.

## Marking a tile

We biject $D_N$ with tilings of length $N-3$ having one distinguished tile. Splitting immediately before the distinguished tile gives a pair of ordinary tilings of total length $N-3$ whose second tiling is nonempty. The ordinary correspondence gives exactly the ordered pairs in the theorem. Concatenation with the first tile of the second tiling marked reverses the split.

For $X$ of minimum 2 with at least three elements, let $b$ be its second element and $C=X\setminus\{2,b\}$. The tail test is $|C|\le\min C$. To see necessity, take a Schreier cover by two blocks and delete their overlap from the block that will not cover 2. The block containing 2 is either a singleton or a pair. For a singleton, $C$ is a subset of the second block. For a pair $\{2,e\}$, the second block is $C$ if $e=b$. If $e>b$, replacing $b$ in the second block by $e$ gives $C$ and preserves the Schreier inequality. Conversely, $\{2,b\}$ and $C$ form a cover whenever the tail test holds.

At $N=4$ the sole set is $\{2,3,4\}$. Assign it the single marked monomer. For $N\ge5$ apply the following disjoint rules.

1. **$N-1\notin X$.** Lower $N$ to $N-1$, apply the map recursively, and append an unmarked monomer. The tail minimum changes only for a singleton tail, which is still Schreier. Raising the maximum in any member of $D_{N-1}$ reverses this operation.
2. **$N-1\in X$, $b>3$, and $|X|\ge4$.** Delete $N$, retain 2, and decrease every other element by one. This gives a member of $D_{N-2}$. The new tail has both its minimum and its size decreased by one, so the tail test is equivalent in both directions. Append an unmarked domino to the recursive image. The inverse increases every element except 2 and appends $N$. When $N=5$ this branch is empty on both sides.
3. **Remaining cases with $N-1\in X$.** If $X=\{2,N-1,N\}$, take $Z=\{2,N-2\}$. Otherwise $b=3$ and $|X|\ge4$. Take $Z$ to be $C\setminus\{N\}$ shifted down by one. Then $Z\in S(N-2)$ and $\min Z\ge3$, again by the tail test. Conversely, every member of $S(N-2)$ either has minimum 2, in which case it must be $\{2,N-2\}$, or has minimum at least 3. In the latter case recover $X=\{2,3,N\}\cup(Z+1)$. Use the ordinary tiling for $Z$ and mark its final tile.

The marked tiling itself identifies its inverse rule. A marked final tile selects rule 3. Otherwise remove the unmarked final tile and invert rule 1 or 2 according to its length. This proves the bijection for every $N\ge4$.

For example, with $N=6$, $X=\{2,3,5,6\}$ gives $Z=\{4\}$, hence three monomers with the last marked. The cut gives boards of lengths 2 and 1, both tiled entirely by monomers, and the ordered pair $(\{3\},\{2\})$. The two maxima sum to 5.

## Evidence and credit

Codex derived the marked-tiling map. The earlier local Kimi attempt in `experiments/sprint/k3/2611.17371_bij.out` already targets this question with a different construction using translations of the two input sets. The generating-function note proves a different statement. No claim of first publication is made here.

The independent set-family enumeration tests all subsets containing the two endpoints and tries each possible second element of a covering block containing 2. The target enumeration tests the ordinary Schreier inequality separately on each factor. The checker compares the entire image with that target and verifies both inverse identities. It passed for every $4\le N\le18$, including all 10,835 pairs at $N=18$. Verification status is a written proof and exhaustive bounded check. [Checker](../experiments/sprint/schreier/marked_tiles.py)
