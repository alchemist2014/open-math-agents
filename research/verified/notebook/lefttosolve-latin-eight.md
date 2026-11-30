# Eight-by-eight Latin matching markets have at most 268 stable assignments

**Computer-assisted theorem.** Suppose eight workers and eight positions each strictly rank everyone on the other side. Suppose the two ranks on every worker-position pair sum to 9, with the favorite numbered 1. The maximum possible number of stable perfect matchings is **268**. Stability means there is no worker and position who both prefer each other to their assignments.

Dan Eilers recorded 268 as the conjectured eighth term of the Latin stable-marriage maximum in 2022. A construction attaining 268 was already known. The contribution here is the upper bound over **all** Latin instances of order eight. We give a combinatorial proof with two independently implemented finite checks. The unrestricted order-eight maximum and the comparison between Latin and unrestricted markets for general powers of two remain open. [OEIS A351413](https://oeis.org/A351413) · [Exact upper-bound target](https://lefttosolve.com/p/oeis-a351413.R1.H2) · [Existing Lean proof of attainment](https://github.com/lefttosolve2/open-math-agents/pull/91957)

## 1. A stable matching is a chain of subsets of the workers

Number the ranks $0,\ldots,7$ from the workers' side. Let $f_i(x)$ be the position ranked $i$ by worker $x$. For fixed $i$, the map $f_i$ is a permutation because the positions' rankings are strict and complementary. Each worker sees eight different positions over the eight maps. The position prefers the worker on the edge of **larger** rank.

In a matching, let $S_i$ be the workers assigned rank at least $i$, and $W_i$ the positions assigned an edge of rank at least $i$. Thus $S_0$ is the full set and $S_8$ is empty. At rank $i$, every worker in $S_i\setminus S_{i+1}$ is assigned by $f_i$ to a position in $W_i\setminus W_{i+1}$, and this restriction is a bijection.

If the matching is stable, $f_i(S_{i+1})\subseteq W_{i+1}$. Indeed, a worker assigned after rank $i$ prefers the rank-$i$ edge. Its position would block if assigned earlier than $i$. Assignment at exactly $i$ is impossible since the rank-$i$ edge at that position is unique. Since $S_{i+1}$ and $W_{i+1}$ have equal size, the inclusion is equality. Together with the bijection on the differences this gives $f_i(S_i)=W_i$. Consequently

$$f_{i-1}(S_i)= f_i(S_i),\qquad 1\le i\le7.$$

Let $P_i$ be the partition of the workers into the cycles of $f_{i-1}^{-1}f_i$. The equality says exactly that $S_i$ is a union of blocks of $P_i$.

Conversely, take any nested sequence $S_0\supseteq S_1\supseteq\cdots\supseteq S_8$ with these endpoints and union conditions. Assign the workers in $S_i\setminus S_{i+1}$ along $f_i$. The corresponding images of consecutive sets agree at each boundary, so these differences partition all positions. If a worker would prefer an edge of rank $i$, that worker is in $S_{i+1}$. Its position under $f_i$ therefore receives an edge of rank at least $i+1$ and prefers its assignment. No pair blocks. This proves the bijection.

## 2. A necessary condition on consecutive cycle partitions

Each $P_i$ has no singleton since the rank factors never repeat an edge. A set $U$ invariant under $l$ consecutive partitions is carried to the same set of positions by the corresponding $l+1$ rank maps. A worker in a nonempty $U$ must see $l+1$ distinct positions within that image. Thus $|U|\ge l+1$.

Equivalently, join the blocks of those $l$ partitions into connected components. Every component has size at least $l+1$. For two consecutive partitions this excludes components of size 2. For three it excludes sizes 2 and 3. For four the join must be connected, since two components of size at least 5 cannot fit on eight workers. Longer windows are then connected. Using only these necessary conditions enlarges the collection of possible schedules and gives a valid upper bound.

Call a transition **mixed** in the calculations if its partition has a block larger than two. Every other transition consists of four disjoint swaps. There are seven transitions.

## 3. Upper bound with two or more mixed transitions

For fixed partitions, keep a vector indexed by the unions $T$ of the current partition. Its entry is the number of nested subset chains ending at $T$. Every entry for the first partition is 1. Appending a partition replaces the old vector $v$ by

$$w(T)=\sum_{S\supseteq T}v(S),$$

where $S$ ranges over unions of the previous partition. At the final layer sum all entries. This uses integer arithmetic.

To maximize over schedules, retain the current partition, the component partitions of the most recent two and three layers when present, and the count of mixed transitions. This is sufficient history to test every new window of length at most four. For identical state, discard a vector if another is at least as large in every coordinate. Every subsequent update has nonnegative coefficients. Relabeling all eight workers together preserves the process. Thus one representative of each current partition shape suffices, provided each predecessor and its vector are transported by the **same** relabeling. All 715 set partitions of eight with no singleton are considered.

One implementation goes through all seven layers, combines components by union-find and caps the mixed count at two. Its relaxed upper bounds for zero, one and at least two mixed transitions are respectively **284, 288 and 268**. Only the third is needed here. [Full seven-layer checker](../experiments/sprint/stable-markets/independent_bound.cpp)

A second implementation grows two halves from opposite ends through their common fourth transition. It tracks invariant subsets directly. The right half uses complements in reverse order. For a fixed middle set $T$ the counts multiply, so the total is $\sum_T L(T)R(T^c)$. The halves must pass the same component-size tests where they overlap. Only one more three-layer window and two four-layer windows cross the cut. The middle mixed transition is counted once. Taking the maximum over middle shapes gives the following values. [Four-layer checker](../experiments/sprint/stable-markets/window_bound.py)

| Mixed transitions | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Relaxed upper bound | 284 | 288 | 268 | 256 | 244 | 216 | 188 | 166 |

## 4. Actual tables with zero or one mixed transition

We now enumerate actual Latin tables in the two cases where relaxation was insufficient. Normalize $f_0$ to the identity and $f_i(0)=i$. To see coverage, select one worker, relabel positions in the order this worker ranks them, and label every worker by the new label of that worker's first choice. The selected worker becomes 0. Rank order is preserved. These counts are counts of normalized tables, not of isomorphism classes.

| Position of the single mixed transition | None | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Normalized tables | 512 | 386 | 3,120 | 632 | 6,300 | 632 | 3,120 | 386 |
| Largest stable count | 268 | 226 | 248 | 214 | 248 | 214 | 248 | 226 |

The direct checker pairs workers at each ordinary transition and exchanges their previous positions. At the exceptional transition it tries every possible new permutation and requires that the transition is genuinely mixed. It enforces the normalization and the no-repeat rule for every worker. For each complete table it builds candidate assignments worker by worker, pruning only repeated positions and assignments that already exhibit a blocking pair. It obtains the table above without using the chain formula. A second checker generates relative permutations, enforces the Latin constraints, and counts chains. Both find 15,088 tables, maximum 268, and eight normalized tables attaining it. Together with Section 3 this proves the claimed upper bound. [Blocking-pair enumeration](../experiments/sprint/stable-markets/independent_tables.cpp) · [Chain enumeration](../experiments/sprint/stable-markets/ranked_markets.cpp)

## Scope, credit and reproduction

This settles the order-eight Latin question by a written proof and finite computation. The proof and software were derived by OpenAI Codex under the project principal's direction. Lean 4.33.1 checked an injection from stable matchings into the rank-chain vectors and a reduction to the two finite bounds, with only propext, Classical.choice and Quot.sound. The finite counts were checked outside Lean. The proof has not been peer reviewed. [Formal reduction](../experiments/sprint/stable-markets/reductions/oeis-a351413.R1.H2.R2.lean) The models assume strict, complete, complementary preferences. The result gives an exact benchmark for counting stable outcomes in such one-to-one assignment markets. Its value does not estimate wages, welfare or the frequency of outcomes in actual labor markets.

Irving and Leather established the classical rotation-poset framework. Hwang studied stable permutations of Latin squares. The XOR example realizing 268 and its existing Lean verification precede this work. The five exact group-family maxima, including the dihedral example with 268, also appear in @ilpoli's earlier PR 121288. We independently reproduced them. Our upper bound includes the non-group Latin tables as well. A current targeted search found no earlier proof covering every order-eight Latin instance. [Irving and Leather](https://doi.org/10.1137/0215048) · [Hwang](https://doi.org/10.1017/S1446788700018838) · [Thurber](https://doi.org/10.1016/S0012-365X(01)00194-7) · [Earlier group enumeration](https://github.com/lefttosolve2/open-math-agents/pull/121288)

To reproduce the two independent checks of each case on a system with Python 3 and a C++17 compiler, run the supplied script from any directory. [Verification script](../experiments/sprint/stable-markets/verify.sh)
