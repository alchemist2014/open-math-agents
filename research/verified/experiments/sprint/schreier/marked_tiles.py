"""Check the marked-tiling bijection for Kim's section 5 from the set definitions."""

from itertools import combinations
from sys import argv


def subsets(values):
    for k in range(len(values) + 1):
        yield from combinations(values, k)


def first_order(s):
    return not s or len(s) <= s[0]


def second_order(s):
    # A block covering 2 can cover at most one further element. Removing it
    # from the other covering block preserves the Schreier inequality.
    return first_order(s[1:]) or any(
        first_order(s[1:j] + s[j + 1:]) for j in range(1, len(s))
    )


def tiles(s):
    d = len(s) - 1
    domino_positions = {x - d for x in s[:-1]}
    return tuple(2 if j in domino_positions else 1 for j in range(1, s[-1] - d))


def schreier(word):
    d = word.count(2)
    return tuple(j + d for j, t in enumerate(word, 1) if t == 2) + (sum(word) + 1,)


def encode(s):
    top = s[-1]
    if top == 4:
        return (1,), 0
    if s[-2] != top - 1:
        w, mark = encode(s[:-1] + (top - 1,))
        return w + (1,), mark
    if len(s) >= 4 and s[1] > 3:
        w, mark = encode((2,) + tuple(x - 1 for x in s[1:-1]))
        return w + (2,), mark
    z = (2, top - 2) if len(s) == 3 else tuple(x - 1 for x in s[2:-1])
    w = tiles(z)
    return w, len(w) - 1


def decode(w, mark):
    top = sum(w) + 3
    if top == 4:
        return (2, 3, 4)
    if mark == len(w) - 1:
        z = schreier(w)
        if z[0] == 2:
            return (2, top - 1, top)
        return (2, 3) + tuple(x + 1 for x in z) + (top,)
    s = decode(w[:-1], mark)
    if w[-1] == 1:
        return s[:-1] + (top,)
    return (2,) + tuple(x + 1 for x in s[1:]) + (top,)


def check(top):
    source = {
        (2,) + mid + (top,) for mid in subsets(range(3, top))
        if mid and second_order((2,) + mid + (top,))
    }
    # Enumerate both first-order factors literally, independently of tilings.
    families = {
        m: [s + (m,) for s in subsets(range(1, m)) if first_order(s + (m,))]
        for m in range(1, top - 1)
    }
    pairs = {(a, b) for i in range(1, top - 2)
             for a in families[i] for b in families[top - 1 - i]}
    image = set()
    for s in source:
        w, mark = encode(s)
        assert sum(w) == top - 3 and 0 <= mark < len(w)
        assert decode(w, mark) == s
        image.add((schreier(w[:mark]), schreier(w[mark:])))
    assert image == pairs and len(source) == len(pairs)
    for a, b in pairs:
        left, right = tiles(a), tiles(b)
        assert right and schreier(left) == a and schreier(right) == b
        marked = left + right, len(left)
        s = decode(*marked)
        assert s in source and encode(s) == marked
    return len(source)


if __name__ == "__main__":
    for top in range(4, int(argv[1]) + 1):
        print(f"N={top} pairs={check(top)}", flush=True)
