"""Exact tests for the vertex and reconstruction in LORENTZ.md."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod
from random import Random


def dot(u, v):
    return u[0]*v[0] - sum(a*b for a, b in zip(u[1:], v[1:]))


def gram(k):
    return [[dot(u, v) for v in k] for u in k]


def determinant(matrix):
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    return sum((-1)**j * x * determinant([row[:j] + row[j+1:] for row in matrix[1:]])
               for j, x in enumerate(matrix[0]))


def minor(G, I, J):
    return determinant([[G[i][j] for j in J] for i in I])


def diagonal(k, l):
    r = len(k)
    G, H = gram(k), gram(l)
    subsets = [i for d in ([2] if r == 4 else range(1, r)) for i in combinations(range(r), d)]
    answer = 0
    for I, J in product(subsets, repeat=2):
        if len(I) != len(J) or 0 not in I:
            continue
        Ic = [i for i in range(r) if i not in I]
        Jc = [j for j in range(r) if j not in J]
        a, b = minor(G, I, J), minor(G, Ic, Jc)
        c, d = minor(H, I, J), minor(H, Ic, Jc)
        answer += (-1)**(sum(I)+sum(J)) * ((a+b)*(c+d) - (a-b)*(c-d))
    return Fraction(answer, 4 if r == 2 else 12)


def independent(k, l):
    # Recover the desired coefficients from determinant evaluations.
    G, H = gram(k), gram(l)
    def value(t):
        return determinant([[a+t*b for a, b in zip(u, v)] for u, v in zip(G, H)])
    if len(k) in (2, 3):
        return Fraction(value(1) - determinant(G) - determinant(H), 2 if len(k) == 2 else 6)
    return Fraction(value(1) + value(-1) - 2*(determinant(G)+determinant(H)), 12)


def conserved(vectors):
    return [*vectors, tuple(-sum(row) for row in zip(*vectors))]


def boost(k):
    return [(Fraction(5*a+3*b, 4), Fraction(3*a+5*b, 4), d, -c) for a, b, c, d in k]


def check_vertices():
    rng = Random(10738)
    def labels(r):
        return conserved([tuple(rng.randrange(-7, 8) for _ in range(4)) for _ in range(r)])
    for r in (2, 3, 4):
        for _ in range(6):
            k, l = labels(r), labels(r)
            expected = independent(k[:-1], l[:-1])
            assert diagonal(k[:-1], k[:-1]) == determinant(gram(k[:-1]))
            assert diagonal(k[:-1], l[:-1]) == diagonal(l[:-1], k[:-1]) == expected
            assert diagonal(boost(k[:-1]), l[:-1]) == expected
            for order in permutations(range(r+1)):
                assert independent([k[i] for i in order[:-1]], [l[i] for i in order[:-1]]) == expected
        print("valence", r+1, "checked all permutations of six conserved pairs and separate boosts")


def check_reconstruction():
    # At a quartic-only vertex this kernel is polynomial and has degree <= 4 in
    # each side. Reconstruct both physical arguments using off-shell color grids.
    p = conserved([(1, 1, 0, 0), (1, -1, 0, 0), (-1, 0, 1, 0)])
    q = conserved([(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)])
    assert all(dot(v, v) == 0 for v in p)
    assert independent(p[:3], q[:3]) == 1
    assert independent(p[:3], p[:3]) == 4
    grid = [1, 2, 3, 4, 5]
    colors = [[tuple(a+t*b for a, b in zip(v, w)) for v, w in zip(p[:3], q[:3])] for t in grid]
    weights = [prod(Fraction(u, u-t) for u in grid if u != t) for t in grid]
    m = [[diagonal(left, right) for right in colors] for left in colors]
    amplitude = [independent(p[:3], left) for left in colors]
    assert [sum(a*b for a, b in zip(row, weights)) for row in m] == amplitude
    assert sum(a*b for a, b in zip(amplitude, weights)) == 4
    print("quartic on-shell target 4, independent-color amplitude 1, bilinear reconstruction 4")


if __name__ == "__main__":
    check_vertices()
    check_reconstruction()
