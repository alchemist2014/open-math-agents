"""Two finite checks of the ordinary coefficients in Gao and Huang's Remark 4.3."""

from collections import Counter
from itertools import permutations, product
from math import factorial, prod


def defining_rows(max_steps):
    # Polynomials in n, stored coefficient-first. Use the source recurrence (4.3).
    previous = [[1]]
    yield previous
    for m in range(1, max_steps + 1):
        row = []
        for k in range(m + 1):
            p = [0] * (m + 1)
            for h in (k - 1, k, k + 1):
                if not 0 <= h < len(previous):
                    continue
                for j, v in enumerate(previous[h]):
                    if h == k + 1:
                        p[j] -= (k + 1) ** 2 * v
                        p[j + 1] += (k + 1) * v
                    else:
                        p[j] += v
            row.append(p)
        yield row
        previous = row


def partitions(labels):
    if not labels:
        yield ()
        return
    first, *rest = labels
    for partition in partitions(rest):
        yield ((first,),) + partition
        for i, block in enumerate(partition):
            yield partition[:i] + ((first,) + block,) + partition[i + 1:]


def alternating(words):
    return sum(all((a < b) == (i % 2 == 0)
                   for i, (a, b) in enumerate(zip(w, w[1:]))) for w in words)


def component_counts(m):
    weights = {}
    for size in range(1, m + 1):
        labels = range(size)
        if size % 2:
            weights[size] = alternating(permutations(labels))
        else:
            # A cycle has its smallest label first, then alternates up and down.
            words = ((0,) + rest for rest in permutations(range(1, size)))
            weights[size] = alternating(words)
    counts = Counter()
    for partition in partitions(range(m)):
        sizes = [len(block) for block in partition]
        odd = sum(s % 2 for s in sizes)
        counts[odd, len(sizes) - odd] += prod(weights[s] for s in sizes)
    return counts


def check_polynomials():
    tested = 0
    for m, row in enumerate(defining_rows(9)):
        objects = component_counts(m)
        for k, p in enumerate(row):
            odd = k + (m - k) % 2
            q = (m - k) // 2
            choices = odd if odd > k else 1
            for j, coefficient in enumerate(p):
                expected = choices * objects[odd, j] * (-1 if (q - j) % 2 else 1)
                assert coefficient == expected, (m, k, j, coefficient, expected)
            assert p[q] == factorial(m) // (factorial(k) * 2**q * factorial(q))
            if q:
                assert 3 * p[q - 1] == -p[q] * q * (2 * odd + q - 1)
            tested += 1
    return tested


def check_walks():
    histories = 0
    for m, row in enumerate(defining_rows(6)):
        for n in range(1, 6):
            counts = Counter()
            for word in product(range(n), repeat=m):
                state = 0
                for move in word:
                    if move:
                        state ^= 1 << (move - 1)
                counts[state.bit_count()] += 1
                histories += 1
            for k, p in enumerate(row):
                value = sum(v * n**j for j, v in enumerate(p))
                assert counts[k] == prod(n - i for i in range(1, k + 1)) * value
    return histories


if __name__ == "__main__":
    print(f"{check_polynomials()} coefficient polynomials passed for 0 <= k <= m <= 9")
    print(f"{check_walks()} individual histories passed for 1 <= n <= 5, 0 <= m <= 6")
