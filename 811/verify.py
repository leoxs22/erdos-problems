"""Verify the finite lemma by integer arithmetic. Run python3 verify.py."""
import json
from pathlib import Path
from model import EQ, P, bits, forbidden, required, seeds, task


def require(ok):
    if not ok:
        raise ValueError("invalid certificate")


def verify(X, groups, node):
    require(type(node) == list)
    if not node:
        require(any((X & g) == 0 for g in groups))
        return 0, 1
    if type(node[0]) == int:
        require(len(node) == 3)
        j, left, right = node
        require(0 <= j < 35)
        a, b = verify(X & ~required[j], groups, left)
        c, d = verify(X & ~forbidden[j], groups, right)
        return 1 + a + c, b + d
    y = [0] * 153
    for a, v in node:
        require(type(a) == type(v) == int and 0 <= a < 153)
        y[a] = v
    strict = [True] * len(groups)
    for u in bits(X):
        score = sum(y[a]*sign for a, sign in EQ[u])
        require(score >= 0)
        if score == 0:
            for b, g in enumerate(groups):
                if (g >> u) & 1:
                    strict[b] = False
    require(any(strict))
    return 0, 1


if __name__ == '__main__':
    require(len(seeds) == 3 and len(P) == 24255)
    for seed in sorted(seeds.values()):
        X, groups = task(seed)
        data = Path(__file__).with_name(str(seed) + '.json').read_text()
        nodes, leaves = verify(X, groups, json.loads(data))
        print(f'{seed}  {nodes} splits  {leaves} leaves  PASS')
