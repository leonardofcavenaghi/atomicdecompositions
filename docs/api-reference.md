---
description: "Python API for gwflags: flag varieties, homogeneous bundles, Gromov–Witten invariants, and small quantum multiplication."
---

# gwflags Python API reference (1.0.6.dev0)

This reference documents the repository-root `gwflags` `1.0.6.dev0` Python API. For the staged execution, Hodge, and connection-analysis wrappers in `1.1.0.dev1`, see the [Flag 1.1.0.dev1 guide](software/flags-1.1.0.md); for toric varieties and the combined application, see the [Toric 1.1.0.dev1 guide](software/toric-1.1.0.md) and [Combined 1.1.0.dev1 guide](software/combined.md).

`gwflags` evaluates decorated-tree formulas with exact Python/Sage
computations. The default numerical path evaluates the
localization sum at two rational torus points; the symbolic path remains
available through `gw_raw`.

## 1. Root systems (`gwflags/rootsystem.py`)

`RootSystemData` stores Bourbaki-numbered simple and positive roots, Cartan and
reflection matrices, coroots, and fundamental weights. All root and weight
arithmetic is exact (`fractions.Fraction`) and semisimple products such as
`A2xA2` are supported.

## 2. Virtual localization (`gwflags/localization.py`)

`GWCalculator` implements genus-zero torus localization on decorated trees
(Kontsevich's graph sum, in the virtual form of Graber–Pandharipande):

- `rfactor(w)` evaluates the fixed-point Euler factor;
- `billey(schubert, vertex)` evaluates a Schubert restriction by Billey's
  formula;
- `omega_lie(w, root_idx, d)` evaluates the invariant-curve edge factor;
- `kappa_gamma(dt)` and `i_vertex(dt, v)` evaluate tree edge/vertex factors;
- `gw_invariant(coh_classes, beta)` sums all valid decorated trees.

The low-level calculator uses an ambient vector indexed by all simple roots.
The public `FlagVariety` methods normalize kept-root coordinates before
calling it.

## 3. Complete-intersection twists (`gwflags/cintersection.py`)

A homogeneous bundle supplies torus weights and invariant-curve restrictions.
For the standard constructors these restrictions come from their supported
weight model. Fixed-point weights alone do not determine the splitting of an
arbitrary non-split bundle along a curve. The module implements:

- `euler_complete_intersection(gw, K, w)` gives the fixed-point Euler class;
- `h_complete_intersection(gw, K, w, root_idx, d)` gives the convex edge
  contribution;
- `gw_complete_intersection(gw, coh_classes, beta, K)` performs the twisted
  localization sum.

Every invariant-curve splitting degree must be nonnegative. This is the
curve-wise convexity condition used by the genus-zero twisted theory. For the standard smooth-zero-locus interpretation, assume global generation
and a regular section whose zero locus is smooth of the expected codimension.

Bundles can be constructed with `O(X, a1, ...)`, `taut_sub(X, node)`,
`taut_quot(X, node)`, `dual`, `osum`, `tensor`, `sym`, `wedge`, and `quot`. The GUI and
CLI also accept compact aliases `O(a1,...)`, `S(node)`, and `Q(node)` with
`X` bound to the current flag. `quot(E, F)` (also `Quot(E, F)`) checks
that the fiber-weight multiset of `F` is contained in `E` with multiplicity
before constructing its weight model. This check does not prove that an
embedding exists or recover arbitrary extension data; the geometric quotient
and its curve restrictions must be justified separately. A legacy split bundle is a list of rows, for
example `[[1], [2]]` for `O(1) + O(2)` on a one-generator space.

## 4. Main interface (`gwflags/__init__.py`)

### `FlagVariety(algebra, roots_that_stay, backend=None, seed=0, novikov_convention="paper")`

`roots_that_stay` is a distinct list of 1-based simple-root nodes not in the
parabolic, in the order used for Picard coordinates. For example,
`FlagVariety("A4", [2])` is `Gr(2,5)`, and
`FlagVariety("A2xA2", [1,3])` is `P² × P²`.

### Curve classes (`beta`)

A curve class is written


$$
\beta=(b_{i_1},\ldots,b_{i_\rho}),
  \qquad (i_1,\ldots,i_\rho)=\texttt{roots\_that\_stay},
$$


where the entries are nonnegative integers in the kept simple-coroot basis.
The public methods accept this compact vector and embed it at the ambient
Bourbaki nodes. A zero-padded ambient vector of length `rank` is also accepted,
but every removed-node entry must be zero. For `A3 --keep 2`, `(1)` and
`(0,1,0)` therefore denote the same line class. The returned GW result and
progress messages use the canonical ambient vector.

### `gw(coh_classes, beta, K=None, progress=None)`

Returns the exact genus-zero invariant
\(\langle\sigma_{u_1},\ldots,\sigma_{u_n}\rangle_{0,n,\beta}\), optionally
Euler-twisted by `K`. The dimension axiom is checked before localization; a
mismatch returns zero. At degree zero this API intentionally returns the
classical cup integral when the insertion codimensions sum to the target
dimension, even with two insertions. This pairing shortcut is not the
definition of an unstable degree-zero GW invariant.

### `expected_degree(beta, n_classes, K=None)`

Returns the codimension sum required by the dimension axiom after normalizing
`beta` and accounting for the bundle rank.

### `fano_index_and_betas(K=None)`

Returns `(I_X, betas)`. With the default ambient curve lattice, `I_X` is
the gcd of the first-Chern coordinates. It is the geometric Fano index when
the chosen coordinates give the integral Picard lattice of the zero locus;
that identification can fail for low-dimensional sections. A constructor with
explicit effective-curve generators instead uses their Chern pairings.

Automatic enumeration uses
\(\langle c_1(TX),\beta\rangle\leq\dim X+1\). This gives a finite
complete supported list only with **strictly positive** Chern pairings on all
enumerated generators. Mixed zero and positive ambient pairings, or a negative
pairing, raise `ValueError` unless supported effective generators supply a
positive bound. Supply `small_quantum_multiplication(..., betas=[...])` for a
geometrically justified finite list or a deliberately truncated computation.
When the entire Chern vector vanishes, multiplication by it is zero, so the
method returns index zero and only the zero class.

### `small_quantum_multiplication(K=None, betas=None, progress=None, workers=0)`

Returns `(M, grading, basis_indices)` for multiplication by `c1(TX)` on the
flag-ambient Schubert sector. `M` is symbolic in `X.novikov_names`. The default `paper` convention keeps ambient node labels for type A (kept nodes `1,3` use `y1,y3`) and uses consecutive kept-root labels for other families. Use `novikov_convention="ambient"` for the previous names, or `"compact"` for consecutive labels for all types. `X.novikov_metadata` records the map without changing the beta lattice. `betas` may be supplied in either accepted beta convention. The matrix
uses input columns and output rows. The grading is diagonal with entries
`codimension − dim(X)/2`, and `basis_indices` indexes `X.classes` and
`X.class_words()` in their returned order. It is the full small quantum-cohomology operator only when the relevant homology
and ambient-completeness hypotheses hold; otherwise it is the flag-ambient block. `workers=N` distributes independent
per-beta blocks over forked processes.

### Other useful methods

- `classes`, `class_words()`, `schubert(word)`, and `pt` expose the minimal
  Schubert representatives;
- `gw_raw(...)` returns the unspecialized symbolic localization sum;
- `eigenvalues(M, at_one=False)` returns the eigenvalues of `M`; with
  `at_one=True` all Novikov variables are first set to one.

## 5. Schubert words and interface syntax

`FlagVariety.schubert(word)` projects an arbitrary Weyl word to its minimal
coset representative for low-level exploratory use. The CLI and browser form
use the following input requirements: each insertion word must be reduced and
minimal for the chosen parabolic. Run `info`/**Space Info**, then copy one of
the printed words (or use the **Add** button). Separate insertions with `|`;
`pt`, `id`, and `e` are accepted shortcuts.

For the compact GUI/CLI bundle field, use `3` or `1,1;2,2` for line-bundle
rows; Python list notation such as `[[3]]` belongs to the Python API. A blank CLI `--classes ""` means zero insertions; `id` means one unit insertion. Symbolic parameter names follow the selected convention, while beta input remains in kept-root order unless zero-padded.

## 6. Minimal reproducible examples

```python
from gwflags import FlagVariety, grassmannian, projective_space
from gwflags.bundles import O, taut_quot, dual, taut_sub, osum, wedge, quot

P2 = projective_space(2)
assert P2.gw([P2.pt, P2.pt], beta=(1,)) == 1
assert P2.gw([P2.pt, P2.pt], beta=(1, 0)) == 1

G = grassmannian(2, 4)
s1, s21, pt = G.schubert((2,)), G.schubert((1, 3, 2)), G.pt
assert G.gw([s1, s21, pt], beta=(1,)) == 1

Q = taut_quot(G, 2)
K = osum(Q, O(G, 1))
M, grading, basis = G.small_quantum_multiplication(K=K)

E = osum(taut_sub(G, 2), Q)
Kq = quot(E, taut_sub(G, 2))
assert Kq.rank == 2
```

