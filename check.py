"""Exact finite-field checks of the tree formulas. Run with python3 -B check.py."""

from functools import cache
from itertools import combinations, permutations
from math import prod
from random import Random

prime = 1_000_000_007
random = Random(10738)
metric = (1,-1,-1,-1)
coupling = {2: 3, 3: 5, 4: 7}
decorations = {r: list(combinations(range(4), r)) for r in coupling}
perms = {r: [(s, (-1)**sum(a>b for j, a in enumerate(s) for b in s[j+1:]))
             for s in permutations(range(r))] for r in coupling}


def total(vectors):
    return tuple(sum(x) % prime for x in zip(*vectors))


def dot(v, w):
    return sum(a*b*c for a,b,c in zip(v,w,metric)) % prime


def determinant(columns):
    return sum(sign*prod(col[i] for i,col in zip(order,columns))
               for order,sign in perms[len(columns)]) % prime


def minor(vectors, axes):
    return determinant([tuple(v[j] for j in axes) for v in vectors])


def gram(vectors, others):
    return determinant([tuple(dot(u,v) for u in vectors) for v in others])


def arbitrary():
    return tuple(random.randrange(prime) for _ in metric)


def test_brackets():
    for r,axes_list in decorations.items():
        for axes in axes_list:
            for _ in range(25):
                h = [arbitrary() for _ in range(r-1)]
                f = [arbitrary() for _ in range(r)]
                left = minor(f,axes)*minor(h+[total(f)],axes)
                right = sum(minor(h+[x],axes) * minor(f[:i]+[total(h+[x])]+f[i+1:],axes)
                            for i,x in enumerate(f))
                assert (left-right) % prime == 0
                omitted = tuple(-x for x in total(f))
                assert (minor(f,axes) + minor(f[:-1]+[omitted],axes)) % prime == 0
    print("fundamental identity and omitted-slot tests", 25*sum(map(len,decorations.values())))


def test_kernel():
    # Four on-shell legs. Sample 128 independent assignments of the external colors.
    # There are 112 decorations, with color relations and a singular kernel.
    p = [(5,0,0,5),(5,0,0,-5),(-5,3,4,0),(-5,-3,-4,0)]
    assert total(p) == (0,)*4 and all(dot(x,x)==0 for x in p)
    colors = []
    for _ in range(128):
        q = [arbitrary() for _ in range(3)]
        colors.append(q + [tuple(-x for x in total(q))])

    def four_point(u, v):
        result = coupling[3]*gram(u[:3],v[:3])
        for j in range(1,4):
            pair = [0,j]
            other = [i for i in range(4) if i not in pair]
            cut = total([p[i] for i in pair])
            term = coupling[2]**2 * pow(-dot(cut,cut),-1,prime)
            for legs in (pair,other):
                term *= gram([u[i] for i in legs],[v[i] for i in legs])
            result += term
        return result % prime

    single = [four_point(q,p) for q in colors]
    rows = [[four_point(q,v) for v in colors]+[a] for q,a in zip(colors,single)]
    # Solve m z = a with every free variable set to zero.
    pivot = []
    for j in range(len(colors)):
        k = len(pivot)
        i = next((i for i in range(k,len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[i], rows[k] = rows[k], rows[i]
        scale = pow(rows[k][j], -1, prime)
        rows[k] = [(scale*x)%prime for x in rows[k]]
        for i,row in enumerate(rows):
            if i!=k and row[j]:
                rows[i] = [(x-row[j]*y)%prime for x,y in zip(row,rows[k])]
        pivot.append(j)
    assert 0 < len(pivot) < len(colors)
    assert not any(row[-1] for row in rows[len(pivot):])
    copied = sum(single[j]*rows[i][-1] for i,j in enumerate(pivot)) % prime
    assert copied == four_point(p,p) != 0
    print("sampled kernel size", len(colors), "rank", len(pivot), "bilinear amplitude", copied)


@cache
def partitions(mask, count):
    if count == 1:
        return ((mask,),)
    groups = []
    first = mask & -mask
    tail = mask ^ first
    remainder = tail
    while remainder:
        if bin(remainder).count("1") >= count-1:
            groups.extend((mask ^ remainder,)+others for others in partitions(remainder,count-1))
        remainder = (remainder-1) & tail
    return tuple(groups)


def amplitude(p, use_minors):
    # Root on the last external leg. Keep the coefficient of the pole
    # as a second component, leaving the unique singular propagator formal.
    assert total(p) == (0,)*4 and all(dot(x,x)==0 for x in p)
    full = (1 << (len(p)-1))-1

    @cache
    def momentum(mask):
        return total([x for j,x in enumerate(p) if mask & (1<<j)])

    @cache
    def current(mask):
        if bin(mask).count("1")==1:
            return 1,0,1
        constant, pole, count = 0,0,0
        for r,coeff in coupling.items():
            for groups in partitions(mask,r):
                vectors = [momentum(s) for s in groups]
                if use_minors:
                    value = sum(prod(metric[i] for i in axes)*minor(vectors,axes)**2
                                for axes in decorations[r])
                else:
                    value = gram(vectors,vectors)
                a,b,c = coeff*value,0,1
                for s in groups:
                    x,y,z = current(s)
                    assert b*y % prime == 0
                    a,b,c = a*x % prime, (a*y+b*x)%prime, c*z
                constant += a
                pole += b
                count += c
        if mask!=full:
            v = momentum(mask)
            denominator = (-dot(v,v)) % prime
            if denominator==0:
                assert pole % prime == 0
                return 0,constant%prime,count
            scale = pow(denominator,-1,prime)
            constant *= scale
            pole *= scale
        return constant%prime,pole%prime,count

    singular = [s for s in range(1,full) if bin(s).count("1")>1 and dot(momentum(s),momentum(s))==0]
    return (*current(full),singular)


def massless():
    u,v,w = [random.randrange(1,prime) for _ in range(3)]
    return tuple((a*w)%prime for a in (1+u*u+v*v,2*u,2*v,1-u*u-v*v))


def side(shared, count):
    legs = [massless() for _ in range(count-2)]
    v = total(legs+[shared])
    x = massless()
    scale = -dot(v,v)*pow(2*dot(x,v),-1,prime) % prime
    legs.append(tuple(scale*a%prime for a in x))
    legs.append(tuple(-a%prime for a in total(legs+[shared])))
    return legs


def test_residues():
    for left_count,right_count in [(4,3),(4,4),(5,4)]:
        k = massless()
        neg = tuple(-x for x in k)
        left = side(k,left_count)
        right = side(neg,right_count)
        regular, residue, count, poles = amplitude(left+right,True)
        assert poles == [(1<<left_count)-1]
        assert (regular,residue,count,poles) == amplitude(left+right,False)
        a,_,_,_ = amplitude(left+[k],False)
        b,_,_,_ = amplitude(right+[neg],False)
        assert residue == a*b % prime != 0
        print("legs", left_count+right_count, "trees",count,"residue",residue)


if __name__=="__main__":
    test_brackets()
    test_kernel()
    test_residues()
