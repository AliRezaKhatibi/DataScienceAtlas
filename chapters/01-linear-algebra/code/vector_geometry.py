"""Small, dependency-free reference implementation for Euclidean geometry."""
from math import hypot, fsum, isfinite


def vector(values):
    result = tuple(float(v) for v in values)
    if not result or not all(isfinite(x) for x in result):
        raise ValueError('expected a nonempty finite vector')
    return result


def pair(x, y):
    x, y = vector(x), vector(y)
    if len(x) != len(y):
        raise ValueError('vector dimensions differ')
    return x, y


def dot(x, y):
    x, y = pair(x, y)
    return fsum(a*b for a, b in zip(x, y))


def norms(x):
    x = vector(x)
    return fsum(abs(a) for a in x), hypot(*x), max(abs(a) for a in x)


def unit(x):
    x = vector(x)
    n = hypot(*x)
    if n == 0:
        raise ValueError('zero vector has no direction')
    return tuple(a/n for a in x)


def cosine(x, y):
    x, y = pair(x, y)
    return max(-1.0, min(1.0, dot(unit(x), unit(y))))


def projection(x, u):
    x, u = pair(x, u)
    direction = unit(u)
    component = dot(x, direction)
    return tuple(component*a for a in direction)


if __name__ == '__main__':
    x, u = (3, 4), (1, 0)
    p = projection(x, u)
    residual = tuple(a-b for a, b in zip(x, p))
    print('L1, L2, L∞:', norms(x))
    print('Projection:', p, 'residual:', residual, 'orthogonality:', dot(residual, u))
