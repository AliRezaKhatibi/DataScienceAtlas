"""Dependency-free Bayes calculations for a binary inspection classifier."""
from math import isfinite


def probabilities(prevalence, sensitivity, specificity):
    values = tuple(float(v) for v in (prevalence, sensitivity, specificity))
    if not all(isfinite(v) and 0 <= v <= 1 for v in values):
        raise ValueError('all inputs must be finite probabilities in [0, 1]')
    return values


def posterior_defect(prevalence, sensitivity, specificity, flagged=True):
    """P(defect | observation), where observation is flagged or not flagged."""
    p, s, t = probabilities(prevalence, sensitivity, specificity)
    defect = p * (s if flagged else 1-s)
    sound = (1-p) * (1-t if flagged else t)
    evidence = defect + sound
    if evidence == 0:
        raise ValueError('conditional probability undefined: zero-probability evidence')
    return defect / evidence


def expected_counts(n, prevalence, sensitivity, specificity):
    """Expected TP, FP, FN, TN counts, not rounded observations."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError('n must be a nonnegative integer')
    p, s, t = probabilities(prevalence, sensitivity, specificity)
    return n*p*s, n*(1-p)*(1-t), n*p*(1-s), n*(1-p)*t


if __name__ == '__main__':
    for p in (0.01, 0.05, 0.10, 0.50):
        print(f'prevalence={p:.0%}: P(defect | flag)={posterior_defect(p,.9,.95):.2%}')
