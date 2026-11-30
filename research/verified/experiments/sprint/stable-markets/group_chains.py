"""Count chains independently for ordered group tables, and print extremal orders."""
from functools import lru_cache
from itertools import permutations


def group_tables():
    cyclic = lambda a, b: (a+b) % 8
    product = lambda a, b: ((a+b) % 4) | ((a^b) & 4)
    binary = lambda a, b: a^b
    def extension(twist):
        def multiply(a, b):
            s, i = divmod(a, 4)
            t, j = divmod(b, 4)
            return ((s^t)*4 + (i + (-j if s else j) + twist*s*t) % 4)
        return multiply
    return [cyclic, product, binary, extension(0), extension(2)]


def check(multiply):
    factors = [tuple(multiply(x,g) for x in range(8)) for g in range(8)]
    assert all(multiply(multiply(x,y),z)==multiply(x,multiply(y,z))
               for x in range(8) for y in range(8) for z in range(8))
    def unions(a,b):
        return tuple(mask for mask in range(256)
                     if {a[i] for i in range(8) if mask >> i & 1}
                     == {b[i] for i in range(8) if mask >> i & 1})
    pairs = {(i,j):unions(a,b) for i,a in enumerate(factors)
             for j,b in enumerate(factors) if i != j}
    @lru_cache(None)
    def ways(layers):
        if len(layers)==0:
            return (1,)
        prev = layers[-2] if len(layers)>1 else (255,)
        dp = ways(layers[:-1])
        return tuple(sum(v for u,v in zip(prev,dp) if u & t == t)
                     for t in layers[-1])
    best=ties=0
    witness=None
    for rest in permutations(range(1,8)):
        order=(0,)+rest
        count=sum(ways(tuple(pairs[i,j] for i,j in zip(order,order[1:]))))
        if count>best:
            best,ties,witness=count,0,order
        if count==best:
            ties+=1
    return best,ties,witness


if __name__ == '__main__':
    for group in group_tables():
        print(check(group),flush=True)
