# From Taylor expansions to numerical derivatives

**Status:** Draft, tested examples; independent review pending.  
**Author:** XVARNA · AI-assisted preparation, 2026-12-04

## Learning objectives

* Derive forward and centered difference formulas from Taylor expansions.
* Explain first- and second-order truncation error and distinguish it from rounding error.
* Apply numerical differentiation as an independent check of analytical derivatives.

## Derivation

For a sufficiently smooth function near $x$ and nonzero $h$, Taylor expansion gives

$$f(x+h)=f(x)+hf'(x)+\tfrac12h^2f''(x)+O(h^3).$$

Rearrange to get $D_+f(x)=[f(x+h)-f(x)]/h=f'(x)+O(h)$. Expanding both $f(x+h)$ and $f(x-h)$, the even-order terms cancel. With bounded third derivative,

$$D_0f(x)=\frac{f(x+h)-f(x-h)}{2h}=f'(x)+O(h^2).$$

The order expresses asymptotic truncation error as $h\to0$ under smoothness assumptions, not an unconditional numerical accuracy guarantee. The formulas fail at a nondifferentiable point; for example $D_0|x|$ at zero equals zero despite the absence of a derivative there.

## Worked example

For $f(x)=x^3$ at $x=1$, the exact derivative is 3. Algebra gives $D_+=3+3h+h^2$ and $D_0=3+h^2$. For $h=0.1$, the estimates are 3.31 and 3.01. For $h=0.01$, they become 3.0301 and 3.0001. Dividing $h$ by 10 divides the leading second-order error by 100.

## Why extremely small steps can be worse

Subtraction of close floating-point values can amplify roundoff after division by $h$. In a simplified absolute-error model, the centered formula has a bound of the form $C_1h^2+C_2u/h$, with unit roundoff $u$, assuming bounded function values and derivatives. Under those assumptions the balancing scale is proportional to $u^{1/3}$, not zero. The constants and scaling depend on the objective; inspect a range of steps instead of trusting a single value.

![Exact-arithmetic forward and centered error formulas for cubic differentiation.](../visuals/finite-difference-errors.svg)

## Reproduce the results

```bash
python chapters/02-calculus-analysis/code/finite_differences.py
python -m unittest discover -s tests -p test_finite_differences.py
```

The [implementation](../code/finite_differences.py) rejects zero, nonfinite or unrepresentable offsets. Numerical gradient checking is useful for detecting mistakes in backpropagation, but it does not replace analytical derivatives or establish differentiability. Non-smooth operations and poorly scaled inputs require particular care.

## Exercises

1. Derive forward and centered differences for $f(x)=x^2$.
2. Explain why the centered difference is exactly correct for quadratic polynomials in exact arithmetic.
3. Give an example where a centered difference appears finite even though the derivative does not exist.

[Worked solutions](../exercises/solutions/taylor-finite-differences.md)

## Further reading

* James Stewart, *Calculus*, Cengage.
* Richard L. Burden and J. Douglas Faires, *Numerical Analysis*, Cengage.
