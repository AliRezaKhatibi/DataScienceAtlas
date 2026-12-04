# The weighted graph Laplacian and cut energy

**Status:** Draft, tested examples; independent review pending.  
**Author:** XVARNA · AI-assisted preparation, 2026-12-04

## Learning objectives

* Construct the adjacency, degree and combinatorial Laplacian matrices of an undirected graph.
* Derive the Laplacian quadratic form and show that the matrix is positive semidefinite.
* Explain the link between graph cuts, connected components and spectral clustering.

## Definitions

Let $G=(V,E)$ be an undirected graph on $n$ vertices, without self-loops, with positive weights $w_{ij}=w_{ji}$ on edges and $w_{ij}=0$ otherwise. Write $W=[w_{ij}]$, $d_i=\sum_j w_{ij}$ and $D=\operatorname{diag}(d_1,\ldots,d_n)$. The combinatorial Laplacian is $L=D-W$.

As $W$ is symmetric, $L$ is symmetric, and every row sums to zero. For $x\in\mathbb R^n$,

$$\begin{aligned}x^TLx&=\sum_i d_i x_i^2-\sum_{i,j}w_{ij}x_ix_j\\&=\frac12\sum_{i,j}w_{ij}(x_i-x_j)^2\\&=\sum_{\{i,j\}\in E}w_{ij}(x_i-x_j)^2\ge0.\end{aligned}$$

The factor of one half prevents double counting when the sum covers ordered pairs. This proves positive semidefiniteness. Zero energy forces $x_i=x_j$ across every positive-weight edge; hence $x$ is constant within each connected component. Conversely, vectors constant on components have $Lx=0$. Thus the nullity of $L$ equals the number of connected components, including isolated vertices.

## Eight-vertex example

Consider two four-cycles with unit-weight edges, connected by a bridge between vertices 3 and 4 of weight $1/4$. The degrees of vertices 3 and 4 are $2.25$, while each other vertex has degree 2.

![Two unit-weight four-cycles linked by one edge of weight 0.25.](../visuals/laplacian-cut.svg)

Use the indicator $x=(1,1,1,1,0,0,0,0)^T$. Every edge inside a group contributes zero; only the weak bridge contributes. Consequently, $x^TLx=0.25$. More generally, if $x=\mathbf{1}_S$, then $x^TLx=\operatorname{cut}(S,V\setminus S)$, the sum of weights crossing the partition. Using $\pm1$ labels instead scales this energy by four.

When a graph has positive degrees, the symmetric normalized Laplacian is $L_{\mathrm{sym}}=D^{-1/2}LD^{-1/2}$. Its energy penalizes differences of degree-normalized coordinates. Isolated vertices require an explicit convention or separate treatment because inverse square roots of zero degrees are undefined. The Laplacian energy is a starting point for spectral clustering, not by itself a complete clustering objective: a constant vector minimizes the unnormalized energy, so extra constraints are essential to obtain a nontrivial partition.

## Reproduce the result

```bash
python chapters/12-graph-science/code/graph_laplacian.py
python -m unittest discover -s tests -p test_graph_laplacian.py
```

The [implementation](../code/graph_laplacian.py) uses a small dense matrix for educational clarity and separately checks edge-list energy. Large graphs should be represented with sparse matrices or adjacency lists.

## Exercises

1. If the bridge weight increases to 3, compute the indicator energy and the degrees of vertices 3 and 4.
2. Remove the bridge. What is the dimension of the Laplacian nullspace and give a basis?
3. Add an isolated ninth vertex. How does nullity change?

[Worked solutions](../exercises/solutions/laplacian-cut-energy.md)

## Further reading

* Fan R. K. Chung, *Spectral Graph Theory*, AMS, 1997.
* Ulrike von Luxburg, *A Tutorial on Spectral Clustering*, Statistics and Computing 17, 395–416 (2007), DOI: 10.1007/s11222-007-9033-z.
