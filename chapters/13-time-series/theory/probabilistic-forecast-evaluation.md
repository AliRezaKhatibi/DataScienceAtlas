# Probabilistic forecast evaluation: quantiles, calibration and sharpness

**Chapter:** 13 · Time Series  
**Status:** Draft — independent mathematical review and runnable extension pending.  
**Author:** XVARNA · AI-assisted preparation, 2026-12-04  
**License:** CC BY 4.0 (educational content)

## Learning objectives

- Interpret predictive quantiles and central prediction intervals.
- Calculate and interpret pinball loss, interval coverage and interval width.
- Compare probabilistic models without using future information.

**Prerequisites:** [Walk-forward validation](walk-forward-validation.md); basic probability and descriptive statistics.

## What is a predictive quantile?

At a forecast origin, a predictive quantile $q_\tau$ represents a threshold for which the conditional predictive distribution places probability $\tau$ at or below it (with the usual generalized-inverse definition for discrete distributions). For a well-calibrated continuous predictive distribution, approximately 90% of comparable outcomes should lie below its 0.9 quantile.

The interval from $q_{0.1}$ to $q_{0.9}$ is a central 80% prediction interval. It describes uncertainty in a future observation, not a confidence interval for a fitted parameter.

## Pinball loss

For an observation $y$, prediction $q$ and quantile level $\tau\in(0,1)$, let $e=y-q$:

$$
L_\tau(y,q)=\max\{\tau e,(\tau-1)e\}.
$$

Underprediction and overprediction receive different penalties. The expected pinball loss is minimized by a predictive quantile; at $\tau=0.5$ it equals half the absolute error.

## Worked example

Consider two forecasts for the same lead time, with predicted quantiles 8, 10 and 14.

| Actual observation | Loss at 0.1 | Loss at 0.5 | Loss at 0.9 | Inside [8,14]? |
|---:|---:|---:|---:|:---:|
| 12 | 0.4 | 1.0 | 0.2 | Yes |
| 16 | 0.8 | 3.0 | 1.8 | No |
| Mean | 0.6 | 2.0 | 1.0 | 50% coverage |

The interval width is 6 in both cases. Empirical coverage here is 50%, but two observations are far too few to assess calibration reliably. A model that achieves higher coverage by producing enormous intervals is not necessarily better.

## Backtest protocol

1. Reuse the same rolling origins, horizons, real-time feature availability and held-out periods for all candidate models.
2. Calculate pinball loss by quantile and lead time; report how series and observations are weighted.
3. For each interval level, report empirical coverage together with mean width; compare with the nominal coverage.
4. Check for crossing quantiles before interpreting intervals. Investigate miscalibration by forecast horizon and relevant subgroups.
5. Keep the final test period separate from tuning and recalibration.

For predictive distributions or samples, consider the continuous ranked probability score (CRPS). Averaging only a handful of quantile losses is not an exact calculation of CRPS.

## Independent collaboration tasks

- Verify the loss calculations and review terminology, particularly for discrete outcomes.
- Add an original visual comparing under- and overprediction at different quantiles.
- Contribute a dependency-free runnable implementation and tests, including boundary cases (crossing quantiles and missing observations).
- Add a calibrated versus miscalibrated synthetic example, reporting seed, sample size and limitations.

These are draft tasks, not completed validation claims. Contributions should include a description of the actual work and accurate authorship.

## Reference

Hyndman, R. J., & Athanasopoulos, G. *Forecasting: Principles and Practice*. OTexts. [Distributional forecast accuracy](https://otexts.com/fpptr/distaccuracy.html).
