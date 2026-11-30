"""Exhaust all possible decimal fixed points up to a given digit length."""
import argparse
import math

from gmpy2 import mpz


def search(limit):
    fixed = []
    size_candidates = 0
    congruent = 0
    lower = mpz(1)
    for length in range(1, limit + 1):
        upper = 10 * lower
        if length == 1:
            # Every positive one-digit input maps to 1. The input 0 maps to 1 too.
            fixed.append((1, 1, 1))
        else:
            # Floating point only seeds the search. The two integer comparisons
            # establish that exp is the first exponent reaching the current block.
            exp = max(1, int((length - 1) / math.log10(length)))
            value = mpz(length) ** exp
            while exp > 0 and value >= length * lower:
                value //= length
                exp -= 1
            while value < lower:
                value *= length
                exp += 1
            assert lower <= value < length * lower
            while value < upper:
                size_candidates += 1
                if (value - exp) % 9 == 0:
                    congruent += 1
                    digits = value.digits()
                    if sum(map(int, digits)) == exp:
                        fixed.append((length, exp, int(value)))
                value *= length
                exp += 1
        lower = upper
    print(f"lengths=1..{limit} size_candidates(d>=2)={size_candidates} "
          f"congruent={congruent} fixed={fixed}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int)
    search(parser.parse_args().limit)
