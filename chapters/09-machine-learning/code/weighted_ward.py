"""Educational population-weighted Ward agglomeration for fixed microclusters."""

from dataclasses import dataclass
from itertools import combinations
from math import isfinite


@dataclass(frozen=True)
class Group:
    count: int
    centroid: tuple[float, ...]
    members: tuple[int, ...]


def merge_cost(a: Group, b: Group) -> float:
    """Increase of within-group SSE for merging a and b."""
    return a.count * b.count / (a.count + b.count) * sum(
        (x - y) ** 2 for x, y in zip(a.centroid, b.centroid, strict=True)
    )


def weighted_ward(centroids, counts, n_clusters):
    """Return final groups and merge costs, using deterministic tie breaks."""
    points = [tuple(map(float, c)) for c in centroids]
    counts = list(counts)
    if not points or len(counts) != len(points):
        raise ValueError('centroids and counts must have equal nonzero lengths')
    if not isinstance(n_clusters, int) or not 1 <= n_clusters <= len(points):
        raise ValueError('invalid target cluster count')
    if any(len(c) != len(points[0]) or not c or not all(map(isfinite, c)) for c in points):
        raise ValueError('centroids must be finite and have a common nonzero dimension')
    if any(not isinstance(n, int) or isinstance(n, bool) or n <= 0 for n in counts):
        raise ValueError('counts must be positive integers')
    groups = [Group(n, c, (i,)) for i, (n, c) in enumerate(zip(counts, points))]
    costs = []
    while len(groups) > n_clusters:
        cost, i, j = min((merge_cost(a, b), i, j)
                         for (i, a), (j, b) in combinations(enumerate(groups), 2))
        a, b = groups[i], groups[j]
        size = a.count + b.count
        center = tuple((a.count * x + b.count * y) / size
                       for x, y in zip(a.centroid, b.centroid, strict=True))
        merged = Group(size, center, tuple(sorted(a.members + b.members)))
        groups = [g for k, g in enumerate(groups) if k not in (i, j)] + [merged]
        costs.append(cost)
    return sorted(groups, key=lambda g: g.members), costs


if __name__ == '__main__':
    for label, counts in [('Unweighted', [1, 1, 1]), ('Population-weighted', [100, 100, 1])]:
        groups, costs = weighted_ward([(0,), (1,), (3,)], counts, 2)
        print(f'{label}: groups={[g.members for g in groups]}, cost={costs[0]:.6f}')
