---
description: How to enter a flag variety G/P in gwflags by its Lie algebra and kept simple roots, with the inputs for the classical homogeneous spaces.
---

# Flag varieties $G/P$ and parabolic subgroups

Specify a complex flag variety $G/P$ by its **Lie algebra**, which determines the complex semisimple Lie group $G$, and its **Kept simple roots**, which determine the parabolic subgroup $P$.

## 1. Root systems and parabolic subgroups

Let $G$ be a complex semisimple Lie group. We use its simply connected form
to label line bundles by fundamental weights: $SL(n)$, $Spin(n)$, or
$Sp(2n)$ in the classical cases. The orthogonal descriptions below can also
be written with $SO(n)$, which has the same flag varieties. Its Lie algebra
$\mathfrak{g}$ is classified by its Cartan type and Dynkin diagram;
simple roots are indexed by Bourbaki node numbers.

A standard parabolic subgroup $P \subset G$ is determined by a subset of the simple roots. In the software, specify $P$ by its kept simple roots (the `--keep` argument in the CLI, or **Kept simple roots** in the GUI). Geometrically, keeping node $k$ corresponds to **crossing out** node $k$ in the Dynkin diagram. This omits the $k$-th simple root from the Levi factor of $P$ (equivalently, it keeps the $k$-th fundamental weight). Thus, if you keep a single node $k$, node $k$ is crossed out, $P$ is a maximal parabolic subgroup, and $G/P$ is a generalized Grassmannian.

## 2. Classical homogeneous spaces

Below is the explicit mapping from classical geometric spaces to their corresponding inputs (Lie algebra, kept simple roots).

### Projective spaces ℙⁿ
The complex projective space $\mathbb{P}^n$ is the space of 1-dimensional subspaces in $\mathbb{C}^{n+1}$.

- **Group:** $G = SL(n+1)$
- **Lie algebra:** $\mathsf{A}_n$ (input `An`)
- **Kept simple roots:** `1` (or `n` for the dual projective space $\mathbb{P}^{n\ast}$)
- **Example:** To construct $\mathbb{P}^4$, enter Lie algebra `A4` and kept simple roots `1`.

### Grassmannians Gr(k, n)
The Grassmannian $Gr(k, n)$ is the space of $k$-dimensional subspaces in $\mathbb{C}^n$.

- **Group:** $G = SL(n)$
- **Lie algebra:** $\mathsf{A}_{n-1}$ (input `A(n-1)`, e.g. `A4` for $n=5$)
- **Kept simple roots:** `k`
- **Example:** To construct $Gr(2, 5)$, enter Lie algebra `A4` and kept simple roots `2`.

### Lagrangian Grassmannians LG(n, 2n)
The Lagrangian Grassmannian $LG(n, 2n)$ parameterizes $n$-dimensional isotropic subspaces of a $2n$-dimensional symplectic vector space.

- **Group:** $G = Sp(2n)$
- **Lie algebra:** $\mathsf{C}_n$ (input `Cn`)
- **Kept simple roots:** `n`
- **Example:** To construct $LG(3, 6)$, enter Lie algebra `C3` and kept simple roots `3`.

### Odd orthogonal Grassmannians OG(n, 2n+1)
This space parameterizes $n$-dimensional isotropic subspaces of a $(2n+1)$-dimensional orthogonal vector space.

- **Group:** $G = SO(2n+1)$
- **Lie algebra:** $\mathsf{B}_n$ (input `Bn`)
- **Kept simple roots:** `n`
- **Example:** To construct $OG(3, 7)$, enter Lie algebra `B3` and kept simple roots `3`.

### Even orthogonal Grassmannians OG(n, 2n) (spinor varieties)
This space has two connected components, each parameterizing one family of $n$-dimensional isotropic subspaces in a $2n$-dimensional orthogonal vector space.

- **Group:** $G = SO(2n)$
- **Lie algebra:** $\mathsf{D}_n$ (input `Dn`)
- **Kept simple roots:** `n` (or `n-1` for the other connected component)
- **Example:** To construct $OG(4, 8)$, enter Lie algebra `D4` and kept simple roots `4`.

### Line bundles on spinor varieties

On the maximal orthogonal Grassmannians above, `O(1)` denotes the primitive
spinor generator. The Plücker determinant line bundle is `O(2)`. This matters
when translating section degrees into Bundle K; the two conventions must not
be interchanged.

## 3. References

For foundations on Lie algebras, root systems, Dynkin diagrams, and the construction of homogeneous spaces, see the following standard texts:

1. Fulton, W., & Harris, J. (1991). *Representation Theory: A First Course*. Springer.
2. Humphreys, J. E. (1972). *Introduction to Lie Algebras and Representation Theory*. Springer.
