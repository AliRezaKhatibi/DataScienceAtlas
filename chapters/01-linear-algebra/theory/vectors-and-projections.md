# Vectors, norms, dot products and orthogonal projection

**Status:** Draft, tested examples; independent review pending.  
**Author:** XVARNA · AI-assisted preparation, 2026-12-04

## Learning objectives

* Interpret a vector as a point or displacement in a feature space.
* Compute Euclidean and Manhattan norms, dot products and cosine similarity.
* Derive orthogonal projection and verify its residual is orthogonal to the target direction.

## From measurements to vectors

A vector $x=(x_1,\ldots,x_d)^T\in\mathbb R^d$ represents a numerical object with $d$ features. A row of a customer data matrix might contain age, number of purchases and total expenditure. Geometry depends on units: a currency-valued feature can dominate an unscaled Euclidean distance. Choose scaling according to domain meaning and fit learned transformations only on training data.

## Norms and distance

For $p\ge 1$, $\|x\|_p=(\sum_i|x_i|^p)^{1/p}$. In particular, $\|x\|_1=\sum_i |x_i|$, $\|x\|_2=\sqrt{\sum_i x_i^2}$ and $\|x\|_\infty=\max_i |x_i|$. Each obeys nonnegativity, definiteness, absolute homogeneity and the triangle inequality. Distance is obtained by applying the norm to $x-y$.

For $x=(3,4)$, the three norms are $7,5,4$. The norm is a magnitude, not an angle; comparing vector lengths does not reveal whether directions align.

## Inner product and cosine

The Euclidean inner product is $x^Ty=\sum_i x_iy_i$. Cauchy–Schwarz gives $|x^Ty|\le\|x\|_2\|y\|_2$, hence the cosine similarity $x^Ty/(\|x\|_2\|y\|_2)$ is in $[-1,1]$ for nonzero vectors. It is undefined when either norm is zero. It is invariant to positive rescaling, although Euclidean distance is not.

One proof of Cauchy–Schwarz: for $y\neq0$, positivity of $\|x-ty\|_2^2$ for all real $t$ implies that at $t=(x^Ty)/(y^Ty)$ the value $\|x\|_2^2-(x^Ty)^2/\|y\|_2^2$ is nonnegative. For $y=0$ the inequality is immediate.

## Derive the projection

To approximate $x$ by a scalar multiple of a nonzero direction $u$, minimize $f(t)=\tfrac12\|x-tu\|_2^2$.

$$f'(t)=-u^Tx+t\,u^Tu,\qquad f''(t)=u^Tu>0.$$

The unique minimizer is $t^*=(u^Tx)/(u^Tu)$, yielding

$$\operatorname{proj}_u(x)=\frac{u^Tx}{u^Tu}u,\qquad r=x-\operatorname{proj}_u(x).$$

Since $u^Tr=u^Tx-(u^Tx)/(u^Tu)\cdot u^Tu=0$, the residual is perpendicular to $u$. This is the one-dimensional instance of least squares.

![Orthogonal projection of x=(3,4) onto the horizontal direction u=(1,0).](../visuals/projection.svg)

For $x=(3,4)$ and $u=(1,0)$, the projection is $(3,0)$ and the residual is $(0,4)$. Their squared lengths add to $9+16=25=\|x\|_2^2$.

## Reference implementation

```bash
python chapters/01-linear-algebra/code/vector_geometry.py
python -m unittest discover -s tests -p test_vector_geometry.py
```

The [implementation](../code/vector_geometry.py) uses the standard library only. It rejects undefined directions and mismatched dimensions. This is pedagogical Python; large-scale numerical work should use vectorized libraries and assess floating-point conditioning.

## Exercises

1. For $x=(2,-3)$ and $u=(1,1)$, calculate the projection and residual and confirm orthogonality.
2. Show that $\operatorname{proj}_u(\operatorname{proj}_u(x))=\operatorname{proj}_u(x)$.
3. Give two vectors with cosine similarity 1 but nonzero Euclidean distance.

[Worked solutions](../exercises/solutions/vectors-and-projections.md)

## Further reading

* Gilbert Strang, *Introduction to Linear Algebra*, Wellesley-Cambridge Press.
* Stephen Boyd and Lieven Vandenberghe, *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*, Cambridge University Press, 2018.
