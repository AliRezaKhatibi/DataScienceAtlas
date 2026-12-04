"""Finite-difference formulas with explicit invalid-step handling."""
from math import isfinite


def _arguments(x,h):
    x,h=float(x),float(h)
    if not isfinite(x) or not isfinite(h) or h<=0:
        raise ValueError('x must be finite and h finite and positive')
    return x,h


def _eval(f,x):
    y=float(f(x))
    if not isfinite(y):
        raise ValueError('nonfinite function evaluation')
    return y


def forward(f,x,h):
    x,h=_arguments(x,h)
    p=x+h
    if not isfinite(p) or p==x:
        raise ValueError('step is not representable')
    return (_eval(f,p)-_eval(f,x))/(p-x)


def centered(f,x,h):
    x,h=_arguments(x,h)
    p,m=x+h,x-h
    if not all(map(isfinite,(p,m))) or p==x or m==x or not isfinite(p-m):
        raise ValueError('step is not representable')
    return (_eval(f,p)-_eval(f,m))/(p-m)


if __name__=='__main__':
    f=lambda x:x**3
    for h in (.1,.01,.001,1e-8,1e-12):
        print(f'h={h:g}: forward={forward(f,1,h):.9f}, centered={centered(f,1,h):.9f}')
