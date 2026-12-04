# Bisection: find a root with a shrinking bracket

**Status:** Draft, tested examples; independent review pending.  
**Author:** XVARNA · AI-assisted preparation, 2026-12-04

## Learning objectives

* Use continuity and a sign change to certify the existence of a root.
* Derive a deterministic absolute error bound after a fixed number of steps.
* Distinguish root-position accuracy from a small residual.

## The invariant

Assume $f:[a,b]\to\mathbb R$ is continuous, $a<b$, and $f(a)f(b)<0$. The intermediate value theorem guarantees at least one root in $(a,b)$. At the midpoint $m=(a+b)/2$, either $f(m)=0$ or one half has endpoints of opposite signs. Keep that half, preserving the root-existence invariant. A sign change is sufficient but not necessary: the root of $f(x)=(x-1)^2$ is not bracketed by a sign change on $[0,2]$.

After $k$ halvings, the interval width is $(b-a)/2^k$. Its midpoint is at most $(b-a)/2^{k+1}$ from some root retained in the bracket. To guarantee midpoint error at most $\varepsilon>0$ in exact arithmetic, take

$$k\ge \max\{0,\lceil\log_2((b-a)/(2\varepsilon))\rceil\}.$$

## Worked example: square root

Let $f(x)=x^2-2$ on $[1,2]$. It is continuous and strictly increasing there, so the bracket contains exactly one root. The first midpoint is $1.5$ and $f(1.5)=0.25>0$, so the new interval is $[1,1.5]$; next midpoint is $1.25$ with negative residual, giving $[1.25,1.5]$.

| Halvings | Retained bracket | Width |
|---:|---|---:|
| 0 | [1, 2] | 1 |
| 1 | [1, 1.5] | 0.5 |
| 2 | [1.25, 1.5] | 0.25 |
| 3 | [1.375, 1.5] | 0.125 |
| 4 | [1.375, 1.4375] | 0.0625 |

![Nested bisection intervals for the square root of two.](../visuals/bisection-brackets.svg)

For $\varepsilon=10^{-6}$, 19 exact halvings suffice for midpoint position error. A small residual $|f(m)|$ does not itself certify a small distance to a root unless further assumptions on slope are available. Conversely, an interval-width criterion gives a positional bound without differentiability.

## Reproduce the results

```bash
python chapters/05-numerical-analysis/code/bisection.py
python -m unittest discover -s tests -p test_bisection.py
```

The [implementation](../code/bisection.py) returns the bracket, midpoint, iteration count and convergence flag. It rejects nonfinite inputs and function values; it never multiplies endpoint function values to test sign (the product may overflow or underflow). Finite-precision rounding can stall interval refinement; it reports failure instead of claiming an unattainable tolerance. The mathematical guarantee assumes continuity and reliable signs, which the code cannot independently certify.

## Exercises

1. How many halvings suffice for midpoint error at most $10^{-4}$ in an interval of width 10?
2. Provide a continuous function that has two roots in an interval but no endpoint sign change.
3. Give a discontinuous function with opposite endpoint signs and no root.

[Worked solutions](../exercises/solutions/bisection.md)

## Further reading

* Richard L. Burden and J. Douglas Faires, *Numerical Analysis*, Cengage.
* Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, SIAM, for the broader role of numerical stability.
