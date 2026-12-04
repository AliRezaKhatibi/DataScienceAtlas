# Conditional probability, Bayes' theorem and base rates

**Status:** Draft, tested examples; independent review pending.  
**Author:** XVARNA · AI-assisted preparation, 2026-12-04

## Learning objectives

* State the difference between $P(A\mid B)$ and $P(B\mid A)$.
* Derive Bayes' theorem using conditional probability and total probability.
* Explain how prevalence affects positive predictive value (precision), even with unchanged sensitivity and specificity.

Prerequisites: events, set intersection and elementary probability.

## Conditional probability

For events $A$ and $B$ with $P(B)>0$, define

$$P(A\mid B)=\frac{P(A\cap B)}{P(B)}.$$

Conditioning changes the reference population. For example, among all manufactured components, the defective fraction is a base rate. Among components flagged by an inspection system, the defective fraction is a posterior probability. These are generally different.

When $P(A)>0$ as well, $P(A\cap B)=P(B\mid A)P(A)=P(A\mid B)P(B)$. Rearranging gives Bayes' theorem:

$$P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}.$$

Since $A$ and its complement partition the sample space, total probability gives $P(B)=P(B\mid A)P(A)+P(B\mid A^c)P(A^c)$. Terms for zero-probability events can be interpreted through their joint probability, which is zero. In the following binary example we assume well-defined conditional rates.

## An inspection example

Suppose 1,000 manufactured parts include 100 defective and 900 sound ones. An inspection classifier flags 90% of defective parts and 5% of sound parts. The respective sensitivity and specificity are therefore 0.90 and 0.95.

![Frequency tree: 100 defective parts include 90 flagged; 900 sound parts include 45 flagged. A total of 135 parts are flagged.](../visuals/bayes-frequency-tree.svg)

| Actual class | Flagged | Not flagged | Total |
|---|---:|---:|---:|
| Defective | 90 | 10 | 100 |
| Sound | 45 | 855 | 900 |
| Total | 135 | 865 | 1000 |

The probability of defect given a flag is $90/(90+45)=2/3$. It is neither the sensitivity (90%) nor the specificity (95%).

If the base rate is $p$, sensitivity $s$, and specificity $t$, then

$$P(D\mid F)=\frac{sp}{sp+(1-t)(1-p)}.$$

At a lower prevalence of 1% with the same conditional rates, the posterior falls to $0.009/(0.009+0.0495)\approx0.1538$. The model has not necessarily changed; the population has. In practical classification, report the target population, calibration and precision alongside recall. Do not equate probabilities estimated from one population with probabilities in another without validating the shift assumptions.

## Try it

```bash
python chapters/03-probability-statistics/code/bayes_base_rates.py
python -m unittest discover -s tests -p test_bayes_base_rates.py
```

The [implementation](../code/bayes_base_rates.py) computes $P(D\mid F)$ and $P(D\mid F^c)$ using the standard library, with explicit input validation and undefined-evidence handling. Model rates are illustrative, not empirical measurements.

## Exercises

1. Recalculate precision when prevalence is 5%, sensitivity 90% and specificity 95%.
2. Derive $P(D\mid F^c)$ from Bayes' theorem and evaluate it for the original example.
3. If the classifier always flags every item, what happens to precision and recall at a nonzero prevalence?

[Worked solutions](../exercises/solutions/bayes-base-rates.md)

## Further reading

* Joseph K. Blitzstein and Jessica Hwang, *Introduction to Probability*, CRC Press.
* Larry Wasserman, *All of Statistics: A Concise Course in Statistical Inference*, Springer, 2004.
