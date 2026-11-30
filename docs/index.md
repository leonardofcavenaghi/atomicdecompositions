---
title: Varieties and quantum cohomology
description: Exact genus-zero localization software for flag and toric varieties, and a catalogue of their complete intersections with quantum multiplication and Hodge data.
---

# Varieties and quantum cohomology

We compute genus-zero Gromov–Witten invariants and small quantum multiplication for complete intersections in flag and toric varieties by exact torus localization, and collect the results in a catalogue. Each entry gives the construction, the exact input, the matrix of quantum multiplication by \(c_1(X)\) on ambient cohomology with its grading, and the Hodge data and atomic invariants we could establish.

[Explore the catalogue](catalog/index.md){ .md-button .md-button--primary }
[Choose and install software](installation.md){ .md-button }

## The catalogue

Browse [surfaces](catalog/surfaces.md), [threefolds](catalog/threefolds.md), [fourfolds](catalog/fourfolds.md), [fivefolds](catalog/fivefolds.md), or the [full index](catalog/index.md). Complete intersections in projective spaces, Grassmannians, other homogeneous spaces and projective bundles sit in one collection, ordered by dimension and construction.

The catalogue has 364 presentations; for 194 of them the coarse Hodge-atom decomposition is complete. [Atomic invariants](catalog/atomic-invariants.md) explains the cyclicity criterion, its hypotheses and the status of the remaining entries.

## Flag and toric inputs

<div class="geometry-grid" markdown>

<div class="geometry-card flags" markdown>

### Flag varieties

A homogeneous space is entered by its Lie algebra, kept simple roots and homogeneous bundles. Use flag 1.0.6.dev0 or 1.1.0.dev1, or the flag workspace of the combined application.

[Localization on flag varieties](methodology.md){ .md-button }
[Flag software guide](software/flags-1.1.0.md){ .md-button }

</div>
<div class="geometry-card toric" markdown>

### Toric varieties

A smooth projective toric ambient is entered by its rays, maximal cones and defining divisors. Use toric 1.1.0.dev1 or the toric workspace of the combined application.

[Localization on toric varieties](toric/mathematics.md){ .md-button }
[Toric software guide](software/toric-1.1.0.md){ .md-button }

</div>
</div>

The current downloads are development versions; the stable flag release [v1.0.5](https://github.com/leonardofcavenaghi/atomicdecompositions/archive/refs/tags/v1.0.5.zip) remains available. See [installation choices](installation.md), [version differences](software/changes.md) and [release notes](releases.md).
