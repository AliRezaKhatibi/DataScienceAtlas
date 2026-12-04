"""Small undirected graph Laplacian and edge-energy example."""
from math import fsum,isfinite


def checked_edges(n,edges):
    if isinstance(n,bool) or not isinstance(n,int) or n < 1:
        raise ValueError('n must be a positive integer')
    result=[]
    seen=set()
    for i,j,w in edges:
        if any(isinstance(v,bool) or not isinstance(v,int) or not 0<=v<n for v in (i,j)) or i==j:
            raise ValueError('invalid edge endpoints')
        pair=tuple(sorted((i,j)))
        w=float(w)
        if pair in seen or not isfinite(w) or w<=0:
            raise ValueError('edges must be unique with positive finite weights')
        seen.add(pair)
        result.append((*pair,w))
    return result


def laplacian(n,edges):
    edges=checked_edges(n,edges)
    L=[[0.0]*n for _ in range(n)]
    for i,j,w in edges:
        L[i][i]+=w
        L[j][j]+=w
        L[i][j]=-w
        L[j][i]=-w
    return L


def energy(n,edges,x):
    edges=checked_edges(n,edges)
    x=tuple(map(float,x))
    if len(x)!=n or not all(map(isfinite,x)):
        raise ValueError('expected one finite coordinate per vertex')
    return fsum(w*(x[i]-x[j])**2 for i,j,w in edges)


def example():
    return [(0,1,1),(1,2,1),(2,3,1),(3,0,1),
            (4,5,1),(5,6,1),(6,7,1),(7,4,1),(3,4,.25)]


if __name__=='__main__':
    L=laplacian(8,example())
    print('Degrees:',[L[i][i] for i in range(8)])
    print('Cut energy:',energy(8,example(),[1,1,1,1,0,0,0,0]))
