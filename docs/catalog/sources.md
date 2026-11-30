---
description: Geometric constructions, identification from toric fans and the meaning of CKP and HLM references.
---

# Geometric constructions and references

Examples are named by their geometric construction: projective spaces, complete intersections in products, or projectivizations of explicit split bundles. Where an example comes from a published classification, its record page cites the entry it was taken from.

## CKP and HLM references

**CKP** refers to Coates–Kasprzyk–Prince, [*Four-dimensional Fano toric complete intersections*](https://arxiv.org/abs/1409.5030). A record citing *Period ID n* has the regularized quantum period listed under that ID in their Table 2; their Tables 3–7 give one toric complete-intersection construction, and our presentation may be a different but isomorphic model. A period ID labels a regularized quantum period, not a variety: equality of periods alone does not identify varieties up to isomorphism. The record files and search keywords keep the short form `CKP-n`.

**HLM** refers to Hausen–Laface–Mauz, [*On smooth Fano fourfolds of Picard number two*](https://arxiv.org/abs/1907.08000). A record citing *No. n* uses case n of their Theorem 1.1 (short form `HLM-n`). For example, No. 29 is the Verra fourfold (whose small quantum cohomology and atomic birational invariants are also studied in Benedetti–Guéré–Manivel–Perrin, [`arXiv:2605.30450`](https://arxiv.org/abs/2605.30450); see also Benedetti–Manivel–Perrin, [`arXiv:2603.17487`](https://arxiv.org/abs/2603.17487), for Gushel–Mukai fourfolds).

## FanoBase

**FanoBase** ([`fanobase.net`](https://fanobase.net/), [*Fano fourfolds in type A*](https://type-a.fanobase.net/), by Belmans, Benedetti, Denisi, Fatighenti, Fernández Píriz, Frassineti, Manivel, Papa, Tanturri, and Tufo) catalogues smooth Fano fourfolds realized as strongly Fano zero loci of homogeneous vector bundles on products of type-\(A\) partial flag varieties, using family labels such as `5-120-31-a`, case-sensitive `ZL62` presentation encodings, and quantum periods and spectra computed with `gwflags`.

## Geometric identification

A **fan** is a collection of strongly convex rational polyhedral cones in a lattice, closed under taking faces, whose cones meet along common faces. It determines a toric variety by gluing affine toric charts. The catalogue specifies its primitive ray generators and maximal cones; completeness means that the cones cover the real vector space of the lattice.

A **primitive collection** is a minimal set of rays not contained together in a cone: every proper subset is contained in a cone. These sets and the integral relations among their generators suggest projective-space, product and split-projective-bundle presentations. To identify the ambient toric variety, one also needs an invertible integral change of lattice coordinates carrying all rays and all maximal cones to the proposed fan. Matching only the rays, primitive relations or dimensions is insufficient.

For a full-dimensional smooth cone, its ray generators form a lattice basis: the determinant is plus or minus one. Expressing every ray in this basis makes the coordinate change integral and excludes an unnoticed finite lattice quotient. For a product of projective spaces, the standard ray blocks each sum to zero, and its maximal cones omit one ray from each block. For a split projective bundle, the twisting data enter the corresponding ray relations. In either case, matching the entire collection of maximal cones gives an isomorphism of the ambient toric varieties.

The defining divisor classes must be identified as well. If a ray has primitive generator \(v_i\) and invariant divisor \(D_i\), the principal divisor of a torus character satisfies

$$
\operatorname{div}(\chi^m)=\sum_i\langle m,v_i\rangle D_i.
$$

These relations convert each full ray-coefficient row of `K` into a divisor class in the geometric basis. In a product of projective spaces, the resulting coefficients are the defining multidegrees.

For a split bundle \(E=\bigoplus_j L_j\) on a base \(B\), the catalogue uses the **quotient convention** for \(\mathbb P_B(E)\). Write \(\pi\) for the projection and \(\xi=c_1(\mathcal O_{\mathbb P_B(E)}(1))\). The fiber-coordinate divisors have classes \(\xi-\pi^*c_1(L_j)\). Thus the converted rows are expressed in \(\xi\) and the pullbacks of the base hyperplane classes. Tensoring every summand by the same line bundle preserves the projective bundle; its tautological class changes accordingly, so the defining divisor classes must be transformed at the same time.

The [exact fan and divisor data](../data/geometric-presentations.json) give the lattice blocks, twisting data and converted degrees for the displayed constructions. This identification concerns the ambient variety and the defining divisor classes. Gromov–Witten computations require their own localization and curve-completeness arguments; primitive cohomology and full atomic decompositions require the separate Hodge-theoretic hypotheses stated with the results.


See [Algebraic-geometry databases](databases.md) for Fanography and related algebraic-geometry databases.
