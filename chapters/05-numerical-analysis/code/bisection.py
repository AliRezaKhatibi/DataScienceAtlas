"""Bracket-preserving scalar bisection, with explicit convergence status."""
from math import isfinite
from typing import NamedTuple


class Result(NamedTuple):
    root: float
    lower: float
    upper: float
    halvings: int
    converged: bool


def bisection(f, a, b, atol=1e-8, max_iter=100):
    a,b,atol = float(a),float(b),float(atol)
    if not all(map(isfinite,(a,b,atol))) or a >= b or atol <= 0:
        raise ValueError('finite ordered endpoints and a positive tolerance are required')
    if isinstance(max_iter,bool) or not isinstance(max_iter,int) or max_iter < 0:
        raise ValueError('max_iter must be a nonnegative integer')
    def evaluate(x):
        y = float(f(x))
        if not isfinite(y):
            raise ValueError('function returned a nonfinite value')
        return y
    fa,fb = evaluate(a),evaluate(b)
    if fa == 0:
        return Result(a,a,a,0,True)
    if fb == 0:
        return Result(b,b,b,0,True)
    if (fa > 0) == (fb > 0):
        raise ValueError('endpoints must have opposite signs')
    for k in range(max_iter+1):
        mid = a+(b-a)/2 if isfinite(b-a) else a/2+b/2
        radius = max(mid-a,b-mid)
        if radius <= atol:
            return Result(mid,a,b,k,True)
        if k == max_iter or mid == a or mid == b:
            return Result(mid,a,b,k,False)
        fm = evaluate(mid)
        if fm == 0:
            return Result(mid,mid,mid,k+1,True)
        if (fm > 0) == (fa > 0):
            a,fa = mid,fm
        else:
            b,fb = mid,fm


if __name__ == '__main__':
    print(bisection(lambda x:x*x-2,1,2,atol=1e-6))
