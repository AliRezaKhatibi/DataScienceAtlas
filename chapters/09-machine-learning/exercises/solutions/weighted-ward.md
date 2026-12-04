# Worked solutions — population-weighted Ward

1. With unit populations, the costs for A+B, A+C and B+C are 0.5, 4.5 and 2, respectively. A+B merges first.
2. Multiplying all initial counts by a positive constant leaves every centroid unchanged and multiplies each merge cost by that constant. The same property holds after every merge, so the ranking is identical except for possible tie-breaking differences.
3. Fixed initial microclusters constrain the set of allowable partitions. Full-data Ward starts from individual samples and can create groups that split or cross these initial microclusters, so its early merges and final hierarchy can differ.

[Return to lesson](../../theory/weighted-ward.md)
