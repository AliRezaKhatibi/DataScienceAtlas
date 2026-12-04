"""Exact scalar quadratic example for gradient descent."""
from math import isfinite


def multiplier(curvature, learning_rate):
    curvature, learning_rate = float(curvature), float(learning_rate)
    if not isfinite(curvature) or not isfinite(learning_rate) or curvature <= 0 or learning_rate <= 0:
        raise ValueError('curvature and learning rate must be finite and positive')
    value = 1 - learning_rate * curvature
    if not isfinite(value):
        raise OverflowError('step-curvature product overflow')
    return value


def trajectory(x0, optimum, curvature, learning_rate, steps):
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 0:
        raise ValueError('steps must be a nonnegative integer')
    x, optimum = float(x0), float(optimum)
    if not isfinite(x) or not isfinite(optimum):
        raise ValueError('initial point and optimum must be finite')
    q = multiplier(curvature, learning_rate)
    result = [x]
    for _ in range(steps):
        x = optimum + q*(x-optimum)
        if not isfinite(x):
            raise OverflowError('iterate is not finite')
        result.append(x)
    return result


if __name__ == '__main__':
    for eta in (.1,.25,.4,.5,.6):
        print(f'eta={eta}: q={multiplier(4,eta):.2f}; x={trajectory(6,2,4,eta,3)}')
