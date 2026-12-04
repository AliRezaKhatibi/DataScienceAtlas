# Walk-forward validation: evaluate forecasts without looking ahead

**Status:** Draft, tested examples; independent review pending.  
**Author:** XVARNA · AI-assisted preparation, 2026-12-04

## Learning objectives

* Explain why random train/test splitting can invalidate a forecast backtest.
* Construct expanding or rolling training windows and an optional gap before validation.
* Evaluate a persistence baseline at multiple forecast origins and interpret errors.

## Forecasting is an ordered problem

If the goal is to forecast future observations, validation must reproduce the information available at the time the forecast would have been issued. Random splitting may place future regimes in the training set and past observations in the validation set. Features must also respect their actual availability times: computing rolling statistics from future observations or fitting preprocessing to the entire series can cause leakage even with an ordered split.

## Split construction

Use zero-based indices $0,\ldots,n-1$. At an origin $o$ (the exclusive end of the available training set), train on $[0,o)$ and evaluate on $[o+g,o+g+h)$ for gap $g\ge0$ and horizon $h\ge1$. The origin advances by a positive stride. An optional rolling window of length $w$ restricts training to $[\max(0,o-w),o)$. A gap can reduce dependence or prevent overlapping labeled intervals, but is not a universal leakage cure: choose it based on the forecasting task and feature/label delays.

![Two walk-forward folds: ordered training, gap, validation, and unused future observations.](../visuals/walk-forward.svg)

For $n=12$, initial training size $4$, $g=1$, $h=2$, and stride $2$, the folds are:

| Fold | Train indices | Gap | Validate indices |
|---:|---|---|---|
| 1 | 0–3 | 4 | 5–6 |
| 2 | 0–5 | 6 | 7–8 |
| 3 | 0–7 | 8 | 9–10 |

The fourth candidate origin would require an observation beyond index 11; it is omitted. If a smaller stride creates overlapping validation periods, the same observation can contribute to multiple forecast errors. Decide whether to aggregate by forecast origin, lead, or distinct time, and state your convention.

## A transparent baseline

Persistence predicts every future step using the last observed training value. For each fold with actual values $y_t$, compare forecast $\hat y_t$ with the absolute error $|y_t-\hat y_t|$. The mean absolute error across all evaluated forecast positions is $\mathrm{MAE}=m^{-1}\sum_{i=1}^{m}|y_i-\hat y_i|$.

On the series $y_t=t$, each fold above has errors 2 and 3. The aggregate MAE is therefore 2.5. This baseline does not consume any gap or validation observations. A model claiming improvement must be compared on the same horizons, folds and information constraints.

## Reproduce the results

```bash
python chapters/13-time-series/code/walk_forward.py
python -m unittest discover -s tests -p test_walk_forward.py
```

The [implementation](../code/walk_forward.py) returns train and validation half-open index intervals and computes a persistence MAE. It is intentionally small and dependency-free. Real forecasting requires timestamp ordering, missing-value policies, sufficient historical coverage, and a final holdout untouched by tuning.

## Exercises

1. Recompute the folds with $g=0$ and the same other parameters.
2. With the original folds and a rolling window of length 3, list the training intervals.
3. Explain why normalizing the full dataset before creating folds leaks information.

[Worked solutions](../exercises/solutions/walk-forward-validation.md)

## Further reading

* Rob J. Hyndman and George Athanasopoulos, *Forecasting: Principles and Practice*, OTexts.
* Trevor Hastie, Robert Tibshirani and Jerome Friedman, *The Elements of Statistical Learning*, Springer.
