"""Independent integer audit of the three C7 trees, without model.py."""
import json
from itertools import combinations, permutations
from pathlib import Path


def require(condition):
    if not condition:
        raise ValueError("certificate failed independent check")


alphabet = tuple(range(7))
pairs = list(combinations(alphabet, 2))
triples = list(combinations(alphabet, 3))
columns = []
types = {}
for permutation in permutations(alphabet):
    incompatible = set()
    for i, j in pairs:
        endpoints = {i, j, permutation[i], permutation[j]}
        if len(endpoints) == 4:
            complement = tuple(k for k in alphabet if k not in endpoints)
            incompatible.add(triples.index(complement))
    for i in alphabet:
        implied = {triples.index(tuple(sorted([i, j, k])))
                   for j, k in enumerate(permutation) if len({i, j, k}) == 3}
        if implied & incompatible:
            continue
        # Encode the two signs in separate lists of row numbers.
        plus, minus = [], []
        if i == 6:
            minus.extend(range(6))
        else:
            plus.append(i)
        for j in alphabet:
            if i == j:
                continue
            row = 6 + 7 * pairs.index(tuple(sorted((i, j)))) + permutation[j]
            (plus if i < j else minus).append(row)
        if all(permutation[x] != x for x in alphabet):
            # Enumerate the marked cycle first, then the remaining cycles.
            seen = set()
            lengths = []
            for x in (i,) + alphabet:
                if x in seen:
                    continue
                start = len(seen)
                while x not in seen:
                    seen.add(x)
                    x = permutation[x]
                lengths.append(len(seen) - start)
            types[lengths[0], tuple(sorted(lengths[1:]))] = len(columns)
        columns.append((permutation, i, implied, incompatible, plus, minus))


def walk(candidates, node):
    require(type(node) is list)
    if node and type(node[0]) is int:
        t, left, right = node
        require(0 <= t < 35)
        return (walk([v for v in candidates if t not in v[0]], left)
                + walk([v for v in candidates if t not in v[1]], right))
    seen_zero = 0
    coeff = [0] * 153
    for k, v in node:
        require(type(k) is int and 0 <= k < 153 and type(v) is int)
        coeff[k] = v
    for _, _, plus, minus, mask in candidates:
        score = sum(coeff[h] for h in plus) - sum(coeff[h] for h in minus)
        require(score >= 0)
        if score == 0:
            seen_zero |= mask
    # A missing bit means the corresponding group has no zero column.
    require(seen_zero != 7)
    return 1


require(len(columns) == 24255)
require(types == {(2, (5,)): 24210, (4, (3,)): 24214, (2, (2, 3)): 24218})
print("eligible columns", len(columns))
for seed in sorted(types.values()):
    p, i, yes, no, _, _ = columns[seed]
    bad = {j for j, x in enumerate(triples) if p[i] in x or (i in x and j not in yes)}
    children = []
    for idx, (q, k, y, n, plus, minus) in enumerate(columns):
        if y & no or n & yes:
            continue
        mask = int(idx == seed) + 2 * int(q == alphabet)
        mask += 4 * int(bool(y & bad) or seed != 24210)
        children.append((y, n, plus, minus, mask))
    tree = json.loads(Path(__file__).with_name(str(seed) + ".json").read_text())
    print(seed, "candidates", len(children), "leaves", walk(children, tree), "PASS")
