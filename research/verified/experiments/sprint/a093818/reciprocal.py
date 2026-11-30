from gmpy2 import mpq


def reciprocal_sum(lo, hi):
    """Sum 1/k exactly over an inclusive interval, combining balanced pieces."""
    if hi - lo < 16:
        return sum((mpq(1, k) for k in range(lo, hi + 1)), mpq(0))
    mid = (lo + hi) // 2
    return reciprocal_sum(lo, mid) + reciprocal_sum(mid + 1, hi)
