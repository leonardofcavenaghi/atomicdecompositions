---
title: "Section of P_{P³}(O ⊕ O(2)^2) by 2ξ"
description: "Exact inputs, ordered basis, quantum multiplication and connection exponents for Section of P_{P³}(O ⊕ O(2)^2) by 2ξ."
keywords: ["HLM-27", "dimension 4", "fourfold", "Complete intersection of codimension 1", "Fano", "quantum cohomology", "Gromov-Witten", "Hodge diamond", "quantum multiplication", "connection exponents", "Hausen Laface Mauz", "HLM", "Section of P_{P³}(O ⊕ O(2)^2) by 2ξ", "split projective bundle", "regularized exponent multiset", "repeated exponents"]
---

# Section of \(\mathbb P_{\mathbb P^{3}}(\mathcal O\oplus \mathcal O(2)^{\oplus 2})\) by \(2\xi\)

**Geometric presentation.** Ambient variety: \(\mathbb P_{\mathbb P^{3}}(\mathcal O\oplus \mathcal O(2)^{\oplus 2})\), in the quotient convention. With \(H\) the pullback of the base hyperplane class and \(\xi=c_1(\mathcal O(1))\), the defining divisors are \(2\xi\).

**Source:** Hausen–Laface–Mauz, [*On smooth Fano fourfolds of Picard number two*](https://arxiv.org/abs/1907.08000), Theorem 1.1, No. 27; see [CKP and HLM references](../sources.md#ckp-and-hlm-references). [Geometric identification](../sources.md#geometric-identification).

**Construction:** Complete intersection of codimension 1. **Dimension:** 4. **Index:** 1. **h(1,1):** 2.


[Catalogue](../index.md) · [Fourfolds](../fourfolds.md)



## Spectrum and connection exponents

**Parameter point:** `y1=2, y2=3`.

Here \(A(\mathbf y)\) is first-Chern quantum multiplication on the returned ambient space, and \(G\) is its centered codimension grading. Columns are images of the ordered basis. [Notation and scope](../notation.md).

\(\chi_{A(\mathbf a)}(z)=\prod_i p_i(z)^{m_i}\), with the monic factors below. Each multiplicity and exponent multiset applies separately at every root \(\lambda\) of the indicated factor.

| Factor \(p_i(z)\) | Distinct roots | Multiplicity \(m_i\) per root |
|---|---:|---:|
| \(z + 6\) | 1 | 4 |
| \(z^{4} - 24 z^{3} - 9000 z^{2} - 775008 z + 15594768\) | 4 | 1 |

**Unit cyclic determinant:** \(\Delta_A(\mathbf a)=0\), in this basis.

**Regularized exponent multisets** \(F_{\mathbf a,\lambda}\), with classes in \(\mathbb Q/\mathbb Z\):

| Spectral condition | \(F_{\mathbf a,\lambda}\) per eigenvalue |
|---|---|
| \(\lambda + 6=0\) | \(\{\!\{\frac{1}{2},\frac{1}{2},\frac{1}{2},\frac{1}{2}\}\!\}\) |
| \(\lambda^{4} - 24 \lambda^{3} - 9000 \lambda^{2} - 775008 \lambda + 15594768=0\) | \(\{\!\{0\}\!\}\) |

Repeated entries retain their multiplicity.

[Exact matrix, ordered basis and grading](../../data/toric-fourfolds.json) · [Hodge data and atomic invariants](../invariants-fourfolds.md#hlm-27). The full atomic interpretation uses the Hodge-space and curve hypotheses stated there.

## Geometry and Hodge diamond

**Positivity:** nef defining divisors.
**Hodge source:** Hausen–Laface–Mauz, No. 27 and Proposition 7.2, [arXiv:1907.08000v3](https://arxiv.org/abs/1907.08000v3).
$\dim X=4$, $\dim Y=5$, codimension $1$, index $1$, $(-K_X)^4=64$, $e(X)=184$.


$$
\begin{array}{ccccccccc}&&&&1&&&&\\&&&0&&0&&&\\&&0&&2&&0&&\\&0&&0&&0&&0&\\0&&20&&138&&20&&0\\&0&&0&&0&&0&\\&&0&&2&&0&&\\&&&0&&0&&&\\&&&&1&&&&\end{array}
$$


Ambient rank: 8; full even rank: 184; full odd rank: 0. The complement of the ambient image in middle cohomology has dimension 176.

For a very general member, universal monodromy fixes $H^4(+) = H^4_{\mathrm{amb}}$ and Picard–Lefschetz makes $H^4(-)$ irreducible non-Tate ($h^{3,1}=20$), giving full rational Hodge-invariant rank $8$.


$$
\begin{aligned}\int_Xc_1^4&=64,&\int_Xc_1^2c_2&=112\\\int_Xc_2^2&=192,&\int_Xc_1c_3&=-56\\\int_Xc_4&=184,&\chi(\mathcal O_X)&=1.\end{aligned}
$$



### Exact toric inputs

Cones use zero-based ray indices; K rows are full ray coefficients. Novikov rows specify the divisor basis.

```python
weights = [[1, 1, 1, 0, 0, 0, 0], [0, 0, 2, 1, 1, 1, 1]]
bundles = [[2, 4]]
rays = [[-1, -1, 0, 0, 0], [0, 1, 0, 0, 0], [1, 0, 0, 0, 0], [-2, 0, -1, -1, -1],
 [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]]
cones = [[0, 1, 3, 4, 5], [0, 1, 3, 4, 6], [0, 1, 3, 5, 6], [0, 1, 4, 5, 6], [0, 2, 3, 4, 5],
 [0, 2, 3, 4, 6], [0, 2, 3, 5, 6], [0, 2, 4, 5, 6], [1, 2, 3, 4, 5], [1, 2, 3, 4, 6],
 [1, 2, 3, 5, 6], [1, 2, 4, 5, 6]]
K = [[2, 0, 0, 4, 0, 0, 0]]
novikov_divisors = [[0, 0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0]]
eval_y = {'y1': 2, 'y2': 3}
```

**Ordered ambient basis:** 

```python
['1', 'x2', 'x0', 'x2^2', 'x0*x2', 'x2^3', 'x0*x2^2', 'x0*x2^3']
```

Curve enumeration: complete 12-image finite-cover bound (verified against the saved 11-class Mori computation).

### Complete curve images

The quotient-bundle quadric avoids the section corresponding to the trivial summand for every smooth Fano member. Projection from that section realizes the fourfold as a finite double cover of \(\mathbb P^3\times\mathbb P^1\) branched in bidegree \((4,2)\). Writing \(H\) and \(L\) for the pullbacks of the hyperplane classes of \(\mathbb P^3\) and \(\mathbb P^1\), we have \(\xi|_X=2H+L\) and \(c_1(TX)=2H+L\).

For an effective curve put \(a=H\cdot C\) and \(b=L\cdot C\), which are nonnegative integers. A contribution to the fourfold quantum operator satisfies \(2a+b\le 5\). In the stated ray order, the ambient image of \(C\) is \((b,b,2a+b,a,a,a,a)\). This yields the twelve candidate ambient curve classes below (without asserting effectivity of every candidate image):

```python
from gwtoric import ToricVariety

ambient = ToricVariety(rays, cones)
betas = [
    [0, 0, 0, 0, 0, 0, 0],
    [1, 1, 1, 0, 0, 0, 0],
    [0, 0, 2, 1, 1, 1, 1],
    [2, 2, 2, 0, 0, 0, 0],
    [1, 1, 3, 1, 1, 1, 1],
    [3, 3, 3, 0, 0, 0, 0],
    [0, 0, 4, 2, 2, 2, 2],
    [2, 2, 4, 1, 1, 1, 1],
    [4, 4, 4, 0, 0, 0, 0],
    [1, 1, 5, 2, 2, 2, 2],
    [3, 3, 5, 1, 1, 1, 1],
    [5, 5, 5, 0, 0, 0, 0],
]
A, G, basis = ambient.small_quantum_multiplication(
    betas=betas, K=K, workers=1, cache=False)
```

Fresh virtual localization on all twelve curve images at two independent exact torus evaluations reproduces the displayed symbolic matrix, ordered basis, and grading exactly.

### Quantum multiplication by $c_1(X)$

Columns are images of basis vectors. All omitted matrix entries are zero; indices are zero based.

```python
basis = ['1', 'x2', 'x0', 'x2^2', 'x0*x2', 'x2^3', 'x0*x2^2', 'x0*x2^3']
```


$$
G=\operatorname{diag}(-2,-1,-1,0,0,1,1,2)
$$


| $i$ | $j$ | $A_{ij}(\mathbf y)$ |
|---|---|---|
| 0 | 1 | $48 y_{1} y_{2}^{2} + 4 y_{2}^{2}$ |
| 0 | 2 | $4 y_{2}^{2}$ |
| 0 | 3 | $2304 y_{1} y_{2}^{3}$ |
| 0 | 4 | $576 y_{1} y_{2}^{3}$ |
| 0 | 5 | $2304 y_{1}^{2} y_{2}^{4} + 22528 y_{1} y_{2}^{4}$ |
| 0 | 6 | $6144 y_{1} y_{2}^{4}$ |
| 0 | 7 | $46080 y_{1}^{2} y_{2}^{5} + 10240 y_{1} y_{2}^{5}$ |
| 1 | 0 | $1$ |
| 1 | 1 | $4 y_{2}$ |
| 1 | 2 | $4 y_{2}$ |
| 1 | 3 | $160 y_{1} y_{2}^{2} + 8 y_{2}^{2}$ |
| 1 | 4 | $4 y_{2}^{2}$ |
| 1 | 5 | $7680 y_{1} y_{2}^{3}$ |
| 1 | 6 | $1920 y_{1} y_{2}^{3}$ |
| 1 | 7 | $6144 y_{1} y_{2}^{4}$ |
| 2 | 1 | $- 4 y_{2}$ |
| 2 | 2 | $- 4 y_{2}$ |
| 2 | 3 | $192 y_{1} y_{2}^{2} - 8 y_{2}^{2}$ |
| 2 | 4 | $48 y_{1} y_{2}^{2} - 4 y_{2}^{2}$ |
| 2 | 5 | $- 384 y_{1} y_{2}^{3}$ |
| 2 | 7 | $2304 y_{1}^{2} y_{2}^{4} - 2048 y_{1} y_{2}^{4}$ |
| 3 | 1 | $1$ |
| 3 | 3 | $8 y_{2}$ |
| 3 | 4 | $4 y_{2}$ |
| 3 | 5 | $48 y_{1} y_{2}^{2} + 12 y_{2}^{2}$ |
| 3 | 6 | $4 y_{2}^{2}$ |
| 3 | 7 | $576 y_{1} y_{2}^{3}$ |
| 4 | 2 | $1$ |
| 4 | 3 | $- 16 y_{2}$ |
| 4 | 4 | $- 8 y_{2}$ |
| 4 | 5 | $640 y_{1} y_{2}^{2} - 24 y_{2}^{2}$ |
| 4 | 6 | $160 y_{1} y_{2}^{2} - 8 y_{2}^{2}$ |
| 5 | 3 | $1$ |
| 5 | 5 | $12 y_{2}$ |
| 5 | 6 | $4 y_{2}$ |
| 5 | 7 | $4 y_{2}^{2}$ |
| 6 | 4 | $1$ |
| 6 | 5 | $- 36 y_{2}$ |
| 6 | 6 | $- 12 y_{2}$ |
| 6 | 7 | $48 y_{1} y_{2}^{2} - 12 y_{2}^{2}$ |
| 7 | 5 | $4$ |
| 7 | 6 | $1$ |
