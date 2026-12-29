"""The finite obstruction for balanced seven-colourings."""
from itertools import permutations, combinations

V = tuple(range(7))
T = list(combinations(V, 3))
identity = tuple(V)


def mask(S):
    return sum(1 << T.index(t) for t in set(S))


def configurations():
    for p in permutations(V):
        pairs = {frozenset((a, p[a])) for a in V if a != p[a]}
        banned = mask(tuple(sorted(set(V)-e-f)) for e, f in combinations(pairs, 2)
                      if e.isdisjoint(f))
        for i in V:
            forced = mask(tuple(sorted(e | {i})) for e in pairs if i not in e)
            if not (forced & banned):
                yield p, i, forced, banned


def equation(p, i):
    # Six equal-mass equations, then the 147 exchange equations.
    if i == 6:
        for j in range(6):
            yield j, -1
    else:
        yield i, 1
    for j in V:
        if j != i:
            e = tuple(sorted((i, j)))
            yield 6 + 7 * list(combinations(V, 2)).index(e) + p[j], (1 if i < j else -1)


def cycle_type(p, i):
    rest = set(V)
    cycles = []
    while rest:
        a = min(rest)
        cyc = set()
        while a in rest:
            rest.remove(a)
            cyc.add(a)
            a = p[a]
        cycles.append((i in cyc, len(cyc)))
    return tuple(sorted(cycles, reverse=True))


P = list(configurations())
EQ = [list(equation(p, i)) for p, i, r, f in P]
seeds = {}
for u, (p, i, r, f) in enumerate(P):
    if all(j != p[j] for j in V):
        seeds[cycle_type(p, i)] = u


def bits(s):
    while s:
        b = s & -s
        yield b.bit_length() - 1
        s ^= b


required = [0] * 35
forbidden = [0] * 35
perms = 0
for u, (p, i, r, f) in enumerate(P):
    b = 1 << u
    for j in bits(r):
        required[j] |= b
    for j in bits(f):
        forbidden[j] |= b
    if p == identity:
        perms |= b


def task(seed):
    p, i, r, f = P[seed]
    X = (1 << len(P)) - 1
    for j in bits(r):
        X &= ~forbidden[j]
    for j in bits(f):
        X &= ~required[j]
    bad = 0
    if cycle_type(p,i) == ((True,2),(False,5)):
        for j,t in enumerate(T):
            if p[i] in t or (i in t and not (r >> j & 1)):
                bad |= required[j]
    else:
        bad = X
    return X, (1 << seed, perms, bad)
