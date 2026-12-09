#!/usr/bin/env python3
"""Exact checks and independent leaf-count enumeration; Python standard library."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial
from decimal import Decimal, localcontext
from pathlib import Path
import json

A = F(53, 100)
THRESHOLD = F(5, 16)


def triple(k, a):
    b = (1-a)/2
    return (a**k + 2*k*a**(k-1)*b + 2*(k+1)*b**k + 2*k*k*a*b**(k-1),
            20*a**3*(2*b)**3 + 20*b**6)


def balanced(k):
    return F(k+1, 2**(k-1))


# Canonical unordered rooted shapes: empty is None, leaf is 'L'.
def join(left, right):
    if left is None:
        return right
    if right is None:
        return left
    return '(' + ','.join(sorted((left, right))) + ')'


@lru_cache(None)
def cat(n):
    if n == 0:
        return None
    if n == 1:
        return 'L'
    return join('L', cat(n-1))


def allocations(r):
    for i in range(r+1):
        for j in range(r-i+1):
            yield i, j, r-i-j


def shape(i, j, l):
    return join(cat(i), join(cat(j), cat(l)))


def multinomial_limit(r, target, a):
    b = (1-a)/2
    ans = F(0)
    for i, j, l in allocations(r):
        if shape(i, j, l) == target:
            coefficient = factorial(r)//(factorial(i)*factorial(j)*factorial(l))
            ans += coefficient*a**i*b**(j+l)
    return ans


def finite_density(r, target, sizes):
    """Enumerate allocations without using the limiting formulas."""
    count = 0
    for i, j, l in allocations(r):
        if shape(i, j, l) == target:
            count += comb(sizes[0], i)*comb(sizes[1], j)*comb(sizes[2], l)
    return F(count, comb(sum(sizes), r))


def fmt(x):
    with localcontext() as c:
        c.prec = 40
        return f'{Decimal(x.numerator)/Decimal(x.denominator):.15f}'


def main():
    spec = json.loads(Path(__file__).with_name('construction.json').read_text())
    assert list(map(F, spec['leaf_proportions'])) == [A, (1-A)/2, (1-A)/2]
    x14, y = triple(14, A)
    assert y == F(1000018048673, 3200000000000)
    assert y-THRESHOLD == F(18048673, 3200000000000) > 0
    lower = F(47, 100)*F(53, 50)**13
    assert 47*53**13 > 100*50**13 and lower > 1
    assert F(29, 2**14) < F(1, 2)
    assert x14 > balanced(14)
    print('Fixed proportions: 53/100, 47/200, 47/200')
    print('E6 density:', y, '=', fmt(y))
    print('E6 excess over 5/16:', y-THRESHOLD, '=', fmt(y-THRESHOLD))
    print('k=14 caterpillar density:', x14, '=', fmt(x14))
    print('k=14 balanced density:', balanced(14), '=', fmt(balanced(14)))
    print('Uniform ratio lower bound at k=14:', fmt(lower), '> 1')
    print('Balanced-point left endpoint bound at k=14:', fmt(F(1,2)+F(29,2**14)), '< 1')
    e6 = join(cat(3), cat(3))
    for a in (F(1,2), F(51,100), F(52,100), A):
        for k in (14, 15, 20, 30, 50):
            x, yy = triple(k, a)
            assert x == multinomial_limit(k, cat(k), a)
            assert yy == multinomial_limit(6, e6, a)
            assert yy > THRESHOLD
            if a == F(1,2):
                assert x < balanced(k)
            if a == A:
                assert x > balanced(k)
    print('Independent multinomial checks: 4 proportions x 5 exponents passed.')
    print('Finite density checks (convergence illustrated, not used in proof):')
    for m in (1, 10, 100, 1000, 10000):
        sizes = (106*m, 47*m, 47*m)
        fx = finite_density(14, cat(14), sizes)
        fy = finite_density(6, e6, sizes)
        # Independent direct finite formulas from the four disjoint root events.
        n, s, t = sizes
        r = 14
        inner = lambda k: comb(s,k)+comb(t,k)+s*comb(t,k-1)+t*comb(s,k-1)
        direct_x = F(comb(n,r)+(s+t)*comb(n,r-1)+inner(r)+n*inner(r-1), comb(sum(sizes),r))
        direct_y = F(comb(n,3)*comb(s+t,3)+comb(s,3)*comb(t,3), comb(sum(sizes),6))
        assert fx == direct_x and fy == direct_y
        print(f'  m={m:5d}: Cat14={fmt(fx)}; E6={fmt(fy)}')
    print('All exact checks passed. The all-k proof is in PROOF.md.')


if __name__ == '__main__':
    main()
