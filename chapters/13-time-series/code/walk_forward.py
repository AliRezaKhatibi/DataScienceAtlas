"""Index-based expanding/rolling forecast validation and persistence baseline."""
from math import fsum,isfinite
from typing import NamedTuple


class Fold(NamedTuple):
    train_start:int
    train_end:int
    valid_start:int
    valid_end:int


def splits(n,initial,horizon,gap=0,stride=1,window=None):
    args=(n,initial,horizon,gap,stride)
    if any(isinstance(v,bool) or not isinstance(v,int) for v in args):
        raise ValueError('split arguments must be integers')
    if n<1 or initial<1 or horizon<1 or stride<1 or gap<0:
        raise ValueError('invalid split arguments')
    if window is not None and (isinstance(window,bool) or not isinstance(window,int) or window<1):
        raise ValueError('window must be a positive integer')
    return [Fold(0 if window is None else max(0,o-window),o,o+gap,o+gap+horizon)
            for o in range(initial,n-gap-horizon+1,stride)]


def persistence_mae(series,folds):
    y=tuple(map(float,series))
    if not all(map(isfinite,y)):
        raise ValueError('series must be finite')
    errors=[]
    for a,b,c,d in folds:
        if not 0<=a<b<=c<d<=len(y):
            raise ValueError('invalid or overlapping fold intervals')
        prediction=y[b-1]
        errors.extend(abs(y[i]-prediction) for i in range(c,d))
    if not errors:
        raise ValueError('no validation observations')
    return fsum(errors)/len(errors)


if __name__=='__main__':
    folds=splits(12,4,2,gap=1,stride=2)
    print(folds)
    print('Persistence MAE:',persistence_mae(range(12),folds))
