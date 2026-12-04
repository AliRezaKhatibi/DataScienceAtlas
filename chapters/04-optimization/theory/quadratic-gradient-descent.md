# Gradient descent: exact stability on a quadratic

**Status:** Draft, tested examples; independent review pending.  
**Author:** XVARNA · AI-assisted preparation, 2026-12-04

## Learning objectives

* Derive a gradient descent iteration from the derivative of a loss.
* Determine the exact stability interval for a positive quadratic.
* Relate step size, curvature and oscillation to larger optimization problems.

## A transparent objective

Let $f(x)=\tfrac12\lambda(x-x_*)^2$, with curvature $\lambda>0$. Its derivative is $f'(x)=\lambda(x-x_*)$. The update $x_{k+1}=x_k-\eta f'(x_k)$ with fixed learning rate $\eta>0$ becomes

$$e_{k+1}=(1-\eta\lambda)e_k,\qquad e_k=x_k-x_*.$$

By induction, $e_k=(1-\eta\lambda)^ke_0$. Convergence for every starting point holds exactly when $|1-\eta\lambda|<1$, equivalently $0<\eta<2/\lambda$. At $\eta=1/\lambda$ the optimum is reached in one exact-arithmetic step. For $1/\lambda<\eta<2/\lambda$ the error alternates sign while shrinking. At $\eta=2/\lambda$ it alternates without decay; larger learning rates diverge for $e_0\ne0$.

![Exact gradient-descent stability as a function of dimensionless step size.](../visuals/gradient-stability.svg)

## Worked example

Take $x_*=2$, $\lambda=4$, $x_0=6$. With $\eta=0.1$, the multiplier is $0.6$, and the first three iterates are $4.4,3.44,2.864$. With $\eta=0.4$, the multiplier is $-0.6$ and iterates are $-0.4,3.44,1.136$. The squared-error objective shrinks by a factor $0.36$ per iteration in both cases. With $\eta=0.6$ the multiplier is $-1.4$, and error magnitude grows.

## Multidimensional implication

For $f(x)=\tfrac12(x-x_*)^TH(x-x_*)$ with symmetric positive-definite $H$, an orthonormal eigenbasis decouples the error into scalar iterations, one for each eigenvalue. Convergence is guaranteed for $0<\eta<2/\lambda_{\max}(H)$. A large condition number $\lambda_{\max}/\lambda_{\min}$ makes it difficult to choose one step size that is fast in all directions. This is a quadratic analysis, not a universal guarantee for nonconvex neural networks.

## Reproduce the results

```bash
python chapters/04-optimization/code/quadratic_gd.py
python -m unittest discover -s tests -p test_quadratic_gd.py
```

The [implementation](../code/quadratic_gd.py) computes explicit iterates and the theoretical error multiplier with standard-library Python. Exact results describe the mathematical iteration; practical floating-point behavior can differ near the optimum.

## Exercises

1. For curvature 8, find the stability interval and the one-step learning rate.
2. Show that $f(x_{k+1})/f(x_k)=(1-\eta\lambda)^2$ when the denominator is nonzero.
3. If a positive-definite Hessian has eigenvalues 1 and 20, explain why $\eta=0.1$ fails to converge for every initial vector.

[Worked solutions](../exercises/solutions/quadratic-gradient-descent.md)

## Further reading

* Jorge Nocedal and Stephen J. Wright, *Numerical Optimization*, Springer.
* Stephen Boyd and Lieven Vandenberghe, *Convex Optimization*, Cambridge University Press.
