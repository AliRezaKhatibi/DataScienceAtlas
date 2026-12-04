# When 1,000 centroids represent 50,000 observations

**Topic:** Machine learning · Hierarchical clustering  
**Status:** Draft, reference implementation tested; independent editorial review pending.  
**Author:** XVARNA · AI-assisted preparation, 2026-12-04

## Learning objectives

* Explain why ordinary clustering of K-means centroids ignores unequal cluster populations.
* Derive the exact increase in within-cluster squared error for merging two pre-existing groups.
* Distinguish adjacency constraints from a requirement that a group stay intact.

Prerequisites: Euclidean distance, weighted means, K-means and hierarchical clustering.

## The two-stage approximation

For a large dataset, first partition the observations into $K$ microclusters using K-means. If the second stage must never split those microclusters, retain their sizes $n_i$ and centroids $\mu_i$, not just the centroids. An unweighted hierarchical algorithm treats a 100-point microcluster and a single observation as equally important, which changes the Ward objective.

![Three microclusters illustrate that the nearest pair of centroids need not be the minimum-cost population-weighted merge.](../visuals/weighted-ward.svg)

## Derivation

Let $W(A)=\sum_{x\in A}\|x-\mu_A\|_2^2$. The centroid of the union of disjoint nonempty groups is

$$\mu_{A\cup B}=\frac{n_A\mu_A+n_B\mu_B}{n_A+n_B}.$$

Expanding each squared difference about its own group mean eliminates the cross term because $\sum_{x\in A}(x-\mu_A)=0$. Thus the objective increase is

$$\begin{aligned}
\Delta(A,B)&=W(A\cup B)-W(A)-W(B)\\
&=n_A\|\mu_A-\mu_{A\cup B}\|^2+n_B\|\mu_B-\mu_{A\cup B}\|^2\\
&=\frac{n_A n_B}{n_A+n_B}\|\mu_A-\mu_B\|_2^2.
\end{aligned}$$

Greedy Ward selects the pair with the smallest $\Delta$. Use the weighted centroid and total population after each merge. The initial within-microcluster error is constant across all candidate merges and does not affect that choice. This produces the exact greedy Ward criterion **conditional on the fixed initial microclusters**; it need not reproduce the unconstrained hierarchy of all individual observations or globally optimize the final partition.

## Worked counterexample

| Microcluster | Centroid | Size |
|---|---:|---:|
| A | 0 | 100 |
| B | 1 | 100 |
| C | 3 | 1 |

Ordinary Ward on the three centroids uses effective counts of 1, choosing A+B, with merge cost $0.5$. Actual populations give:

| Pair | Population-weighted cost |
|---|---:|
| A+B | 50 |
| A+C | 8.910891 |
| B+C | 3.960396 |

Population-weighted Ward chooses B+C. Its updated centroid is $103/101$. The two approaches genuinely differ even in one dimension.

## Reproducible implementation

From the repository root:

```bash
python chapters/09-machine-learning/code/weighted_ward.py
python -m unittest discover -s tests -p test_weighted_ward.py
```

The [implementation](../code/weighted_ward.py) uses only Python's standard library. It is an intentionally simple reference algorithm, with worst-case cubic time in the number of initial groups; it is not a production-scale implementation. It outputs the partition of the microclusters, whose labels can then be indexed by original K-means labels. With many groups, use a validated optimized implementation or a heap/appropriate linkage update instead of the naive repeated scan.

## Connectivity is a different constraint

In scikit-learn, the connectivity argument specifies adjacency for proposed merges, not an immutable must-link assignment of observations to initial groups. A disconnected graph may be completed internally so the tree can continue. The reference example was confirmed with scikit-learn 1.8.0. Compressing observations into microclusters before the second stage guarantees those initial groups remain intact; a block-diagonal connectivity matrix alone does not.

## Exercises

1. Recompute the three costs with unit populations. Which pair merges first?
2. Show that if every initial microcluster has the same positive size, the weighted and unweighted Ward merge order is the same, barring ties.
3. Explain why the two-stage hierarchy is not necessarily the hierarchy from full-data Ward.

[Worked solutions](../exercises/solutions/weighted-ward.md)

## References and further reading

* Ward, J. H. (1963). Hierarchical grouping to optimize an objective function. *Journal of the American Statistical Association*, 58(301), 236–244. [DOI](https://doi.org/10.1080/01621459.1963.10500845).
* [SciPy hierarchical linkage documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.linkage.html).
* [scikit-learn clustering user guide](https://scikit-learn.org/stable/modules/clustering.html).
* Motivation: public [scikit-learn discussion 32703](https://github.com/scikit-learn/scikit-learn/discussions/32703). This lesson provides an independent derivation and example, not an upstream contribution or endorsement.
