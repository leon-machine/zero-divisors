---
id: synthesis.imported-mod-two-kunneth-formula
kind: claim
version: 1
title: 'Imported: the mod-2 Künneth formula for products of finite cell complexes'
status: imported
region: synthesis
subject: walls
tags: [classical-theorem]
proposed_by:
  kind: ai
  session: maintainer-2026-12-22
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.5
  role: proposal and drafting
  source: maintainer pass 2026-12-22
review: draft
imported_from:
- citation: 'A. Hatcher, Algebraic Topology, Cambridge University Press (2002).'
  key: Hatcher2002
  locator: 'the Künneth formula for the cohomology ring of a product, in the chapter on cohomology; cited from memory, not read'
extraction:
  note: >-
    Imported, by decision of 22 December 2026, so that clause (4) of
    synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs can pin the one classical formula
    it used as an in-statement hypothesis. NOT checked against the source: the primary text was not read, and the
    statement and its place there are cited from memory; no theorem or page number is given because none was
    verified. Stated only in the form that clause needs: coefficients in the field of two elements, finitely many
    factors, finite cell complexes. That a compact smooth manifold is a finite cell complex (by triangulation) is
    part of what is cited from memory. Not part of this Fact: other coefficients, the torsion terms over the
    integers, infinite complexes, and the relative form. Topological: a statement about the cohomology of a
    product space, written in its source's language.
  maintainer_pass_2026_12_22:
    by: maintainer-2026-12-22
    date: '2026-12-22'
    note: 'Created by the maintainer pass of 22 December 2026, by decision of that day: the mod-2 Künneth formula imported as one Fact, in the form used for the height of a sum of classes on a product of walls.'
outside_ga:
  kind: imported
  why: 'A classical theorem of algebraic topology (the mod-2 cohomology ring of a product of finite cell complexes is the tensor product of the rings of the factors), taken from the literature and stated in its source''s language; it has no geometric-algebra form.'
---

## formal
Let $X_{1}, \dots, X_{N}$ be finite cell complexes (compact smooth manifolds are of this kind) and $\mathrm{pr}_{i} : X_{1} \times \dots \times X_{N} \to X_{i}$ the projections. The map
\[
H^{*}(X_{1}; \Z_{2}) \otimes \dots \otimes H^{*}(X_{N}; \Z_{2}) \to H^{*}(X_{1} \times \dots \times X_{N}; \Z_{2}), \qquad a_{1} \otimes \dots \otimes a_{N} \mapsto \mathrm{pr}_{1}^{*}a_{1} \cup \dots \cup \mathrm{pr}_{N}^{*}a_{N},
\]
the tensor products being over the field $\Z_{2}$, is an isomorphism of graded rings. A topological statement, flagged as such. \emph{Provenance:} \cite{Hatcher2002}, cited from memory, primary text not read; no theorem number is given because it was not verified.

## technical
With coefficients in the field of two elements, the cohomology ring of a product of finite cell complexes is the tensor product of the cohomology rings of the factors, the isomorphism being the cup product of the classes pulled back from the factors. So classes pulled back from different factors satisfy no relation beyond those that hold in each factor: if $1, x, \dots, x^{h-1}$ are nonzero in one factor, the products of such powers taken from the different factors are linearly independent. The series uses this to compute which powers of a sum of classes, one from each factor, vanish on a product of walls. The statement is cited from memory and has not been checked against the source.

## lay
Topologists attach to a space an algebra that records its holes and twists. When two spaces are placed side by side to form a product, and one keeps track only of odd and even, the algebra of the product is built from the algebras of the two pieces with nothing added and nothing lost. The collection uses this standard formula to follow the twisting of a product of walls. It is quoted from memory and has not been checked against the original text.

## one-liner
For finite cell complexes, $H^{*}(X_{1} \times \dots \times X_{N}; \Z_{2}) \cong H^{*}(X_{1}; \Z_{2}) \otimes \dots \otimes H^{*}(X_{N}; \Z_{2})$ as rings, by the cup product of pulled-back classes (Künneth; Hatcher 2002; cited from memory, primary text not read).
