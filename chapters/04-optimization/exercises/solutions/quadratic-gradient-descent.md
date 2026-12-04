# Solutions — quadratic gradient descent

1. The interval is $0<\eta<1/4$. The one-step learning rate is $1/8$.
2. Substitute $f(x_k)=\lambda e_k^2/2$ and $e_{k+1}=(1-\eta\lambda)e_k$. The common prefactor cancels.
3. In the eigenvector direction of curvature 20, the multiplier is $1-0.1(20)=-1$. Any initial error with a nonzero component in that direction oscillates forever in exact arithmetic.

[Return to lesson](../../theory/quadratic-gradient-descent.md)
