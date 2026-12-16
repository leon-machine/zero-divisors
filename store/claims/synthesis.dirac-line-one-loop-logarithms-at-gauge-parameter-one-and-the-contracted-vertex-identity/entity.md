---
id: synthesis.dirac-line-one-loop-logarithms-at-gauge-parameter-one-and-the-contracted-vertex-identity
kind: claim
version: 1
title: 'Dirac-line logarithms at gauge parameter one and the contracted vertex, given loop rules'
status: proved
region: synthesis
subject: quantum-fields
tags: [gauge-fields, running-and-unification, recovers-known-physics]
proposed_by:
  kind: ai
  session: 2026-12-16-daily
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: idea, direction and review
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-16-daily
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms@1
  - synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_colour_identities_on_the_stored_doublet_and_triplet
- kind: check
  ref: check.py::check_the_same_average_returns_the_stored_ghost_two_point_and_ghost_vertex_values
- kind: check
  ref: check.py::check_dirac_line_logarithms_and_the_third_form_of_the_relation
- kind: check
  ref: check.py::check_ward_pair_and_the_vertex_contracted_with_its_momentum
lineage:
  motivated_by:
  - synthesis.one-loop-qed-in-the-spacetime-algebra
  - synthesis.one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field
  - synthesis.one-loop-self-energy-and-vertex-extend-with-the-ward-identity-holding-at-a-common-cut-off-length
  - synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops
  - synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields
  - synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills
extraction:
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Filed against attack item 1 of op.qft-non-abelian-gauge-fields ("Left at one loop: the Dirac line's
    self-energy and vertex with a gauge quantum") and against the record's open item on identities with one
    contracted leg and for vertices. The result is a theorem about the one-loop expressions that the covariant
    rules define on a Dirac line, Hypothesis (RD) of the statement, the extension to external Dirac lines of
    Hypothesis (R) of the stored result on the gauge-field self-energy; it does not derive (R) or (RD), which
    stay the premised part of clause (K4) of the Krein-form premise, and it has no assumes edge. It does not
    say that the interacting charge exists, and it removes no clause of that premise. The premise, the stored
    one-loop electrodynamics, the stored zero-momentum subtraction, the stored extension at a common cut-off
    length and the stored gauge-change result are in lineage or cited by mention only: the abelian integrands
    and their Ward pair are restated and reproved here, and the comparison with the stored abelian
    coefficients (1 for the momentum term and 4 for the mass term at gauge parameter one, the values xi and
    3 + xi of the stored extension result) is made against literal values. Tests registered before the
    computation and their outcome: the difference of the two logarithms is C with no dependence on the Casimir
    value of the matter module or on the mass (it is; two modules, two masses); at C = 0 the two logarithms
    agree by the normalisation of (RD), which fixes the relative sign of the two integrands by the abelian
    Ward pair, and their values 1 and 4 agree with the stored kernels' xi and 3 + xi at xi = 1 (they do); the same average returns the stored ghost values -1/2
    and 1/8 + 3/8 (it does; the three-quantum vertex is not recomputed here); the vertex logarithm needs no
    choice of external momenta or routing (the part of degree -4 does not contain them; two routings of the
    self-energy agree). A second route to the difference is clause (v), which does not use the averages of
    the vertex. Not treated: gauge parameters other than one, finite parts, chiral couplings, masses that do
    not commute with the generators, scalar matter, the identification of the last two terms of clause (v)
    with one-loop functions of a ghost and a Dirac line. Literature, from memory and not used as a premise:
    the one-loop renormalisation constants of a non-abelian gauge theory in covariant gauges and the identities
    of Slavnov and of Taylor (textbook values Z_2 = 1 - C_F and Z_1F = 1 - (C_F + C) in these units at gauge
    parameter one); none was read in this session. Ledger: transport-absent.
---

## formal
Units, signature and conventions of Theorem \claimref{synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms} (the gauge-loop theorem): a simple gauge algebra with basis $T_{a}$ orthonormal for a positive invariant form, $[T_{a}, T_{b}] = f_{abc}T_{c}$ with $f$ totally antisymmetric and $\sum_{c,d}f_{acd}f_{bcd} = C\,\delta_{ab}$ (for a product of simple ideals every statement below holds for each ideal, with its own $C$, $C_{F}$ and coupling); a Dirac multiplet with values in a real module $W$ with generators $X_{a}$, $[X_{a}, X_{b}] = f_{abc}X_{c}$, of index $T$, with one mass $m$, coupled through its vector current (the vertex $u\,X_{a}$); the cubic vertex $V(1,2,3)$ of three gauge quanta (polarisation, momentum), momenta summing to zero; the average $\mathcal{A}$ over the directions of the loop momentum $\ell$ of $Q(\ell)^{2}$ times the part of an integrand homogeneous of degree $-4$ in $\ell$, taken in the form after the Wick rotation; the logarithmic part of a one-loop function is $\mathcal{A}$ of its integrand times $\tfrac{g^{2}}{16\pi^{2}}\ln L$, relative to its tree function. In addition let $C_{F} \ge 0$ be the Casimir value of $W$: $\sum_{b}X_{b}X_{b} = -C_{F}$ on $W$ (a hypothesis on the module; it holds when $W$ has no proper submodule over the numbers of the multiplet). All products are Clifford products of $\Cl(1,3)$; $e_{c}$ is a frame and $e^{c}$ its reciprocal; the Dirac line is $S(q) = (q - m)^{-1} = (q + m)/(Q(q) - m^{2})$. For a vector $h$ put
\[
\sigma(p; \ell) = -\frac{\sum_{c}e^{c}\,S(p - \ell)\,e_{c}}{Q(\ell)}, \qquad \lambda(h; p', p; \ell) = -\frac{\sum_{c}e^{c}\,S(p' - \ell)\,h\,S(p - \ell)\,e_{c}}{Q(\ell)},
\]
\[
\nu(h; p, k; \ell) = \frac{\sum_{c,d}e_{d}\,S(p - \ell)\,e_{c}\;V\bigl((h, k), (e^{c}, -\ell), (e^{d}, \ell - k)\bigr)}{Q(\ell)\,Q(\ell - k)} .
\]
\emph{Hypothesis (RD), the covariant loop rules on a Dirac line at gauge parameter one.} The one-loop functions with two external Dirac lines are the sums of contractions that Hypothesis (R) of the gauge-loop theorem defines when the pieces of the stored tree tensor of a Dirac line are added (Theorem \claimref{synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level}(ii): the vertex $u\,X_{a}$, the line $S$, and the exchange term $f_{abc}X_{c}\,V/(-Q(q))$ with its stored sign, the value $-1$ of that theorem's parameter): the line $-u\cdot w/Q(k)$ on every internal gauge line; equivalently (argued in the proof), the part bilinear in a Dirac background of $\tfrac12\mathrm{Tr}\ln$ of the second variation of the stored density with its Dirac term, after the Dirac fluctuation is eliminated. Written out, for a Dirac line of incoming momentum $p$, relative to the tree functions $p - m$ and $X_{a}h$ and in units of $g^{2}$, the integrands are
\[
\text{two-point:}\quad -\sum_{b}X_{b}X_{b}\;\sigma(p; \ell); \qquad \text{vertex, a quantum } (h, k, a) \text{ emitted, } p' = p - k\text{:}\quad \sum_{b}X_{b}X_{a}X_{b}\;\lambda(h; p', p; \ell) + \sum_{b,c}f_{abc}X_{c}X_{b}\;\nu(h; p, k; \ell) .
\]
\emph{Where the unit stands.} No imaginary unit is written: the factors of the field theory's unit from the vertices, the lines and the Wick rotation are one coefficient collected in front of each product (on a massive Dirac line the right unit of the conventions, not a factor inside the Clifford product), fixed by the tree normalisation; left multiplication by $I_{4}$ is never used. $F_{2}$, $F_{m}$ and $FV$ are the logarithmic coefficients of the term in $p$ and of the term in $m$ of the two-point function and of the vertex, each relative to its tree term.
\begin{enumerate}
\item[(i)] \emph{(Colour; proved.)} $\sum_{b}X_{b}X_{a}X_{b} = -(C_{F} - \tfrac12 C)\,X_{a}$ and $\sum_{b,c}f_{abc}X_{c}X_{b} = -\tfrac12 C\,X_{a}$. For the stored gauge bivectors: $(C, C_{F}) = (2, \tfrac34)$ on the weak doublet and $(3, \tfrac43)$ on the colour triplet (computed).
\item[(ii)] \emph{(The three averages; proved, the averages computed exactly.)} With $p$ and $m$ scaled together, the part of $\sigma$ of degree $-4$ in $\ell$ has $\mathcal{A} = p - 4m$, for the loop momentum on the gauge line and on the Dirac line alike. At zero external momenta $\lambda$ and $\nu$ are homogeneous of degree $-4$ with
\[
\mathcal{A}(\lambda) = -h, \qquad \mathcal{A}(\nu) = -3h .
\]
External momenta, the mass and the routing of the loop momentum enter $\lambda$ and $\nu$ only in parts of degree $-5$ and lower, so the vertex average needs no choice of them; the averages concern large loop momentum only.
\item[(iii)] \emph{(The logarithms and the third form of the relation; proved, given (RD).)}
\[
F_{2} = C_{F}, \qquad F_{m} = 4\,C_{F}, \qquad FV = (C_{F} - \tfrac12 C) + \tfrac32 C = C_{F} + C, \qquad FV - F_{2} = C ,
\]
the first part of $FV$ from the term with two Dirac lines and the second from the term with the cubic vertex. So, with the values $V_{3}$, $G_{2}$, $GhV$, $Gh_{2}$ of clause (iv) of the gauge-loop theorem,
\[
FV - F_{2} = GhV - Gh_{2} = V_{3} - G_{2} = C :
\]
the coupling read from the Dirac vertex has the same logarithm as the coupling read from the ghost vertex and from three gauge quanta. The difference does not depend on $C_{F}$, on the index or on the mass. At $C = 0$ it is the relation $FV = F_{2}$ of the abelian pair, with the coefficients $1$ and $4$ of the momentum and mass terms at gauge parameter one (the values $\xi$ and $3 + \xi$ of \claimref{synthesis.one-loop-self-energy-and-vertex-extend-with-the-ward-identity-holding-at-a-common-cut-off-length}, clause (i)).
\item[(iv)] \emph{(The running coefficient read from the Dirac vertex; computed, its reading argued.)} The amputated Dirac vertex divided by the two-point normalisations of its legs gives $\mu\,dg/d\mu = b\,g^{3}/(16\pi^{2})$ with $b = -2\bigl(FV - F_{2} - \tfrac12 G_{2}\bigr) = -\tfrac{11}{3}C + \tfrac43 T$, the value of clause (v) of the gauge-loop theorem: a third reading of the stored value, not a new derivation of $b$ (it uses the stored $G_{2}$).
\item[(v)] \emph{(The vertex contracted with its momentum; proved, for every term of the integrand and with the mass.)} For all $p$, $k$, $\ell$ at which the lines are defined, with $p' = p - k$,
\[
\lambda(k; p', p; \ell) = \sigma(p'; \ell) - \sigma(p; \ell),
\]
\[
\nu(k; p, k; \ell) = \sigma(p'; \ell - k) - \sigma(p; \ell) + \frac{S(p)^{-1}S(p - \ell)\,S(p)^{-1} - S(p')^{-1}S(p - \ell)\,S(p')^{-1} - 2k}{Q(\ell)\,Q(\ell - k)} .
\]
So the vertex integrand of (RD) at $h = k$ is $X_{a}$ times
\[
-(C_{F} - \tfrac12 C)\bigl(\sigma(p'; \ell) - \sigma(p; \ell)\bigr) - \tfrac12 C\bigl(\sigma(p'; \ell - k) - \sigma(p; \ell)\bigr) + \frac{C\,k}{Q(\ell)Q(\ell - k)} - \frac{C}{2}\,\frac{S(p)^{-1}S(p - \ell)S(p)^{-1} - S(p')^{-1}S(p - \ell)S(p')^{-1}}{Q(\ell)Q(\ell - k)} .
\]
Under Hypothesis (Sh) of the gauge-loop theorem the first two terms integrate to $C_{F}$ times the difference of the integrals of $\sigma(p; \cdot)$ and $\sigma(p'; \cdot)$, which with the tree term $k = S(p)^{-1} - S(p')^{-1}$ is the difference of the two-point functions at $p$ and $p'$; the third term is the tree vertex $X_{a}k$ times $C$ times the scalar function with integrand $1/(Q(\ell)Q(\ell - k))$, whose average is $1$; the fourth has a factor $S(p)^{-1}$ on the right or $S(p')^{-1}$ on the left, vanishes between the projectors $(p' + m)$ and $(p + m)$ of an on-shell line, and has no part of degree $-4$. The third and fourth terms come from the products of ghost-vertex factors $\ell^{c}\ell^{d} - (\ell - k)^{c}(\ell - k)^{d}$ of clause (i) of the gauge-loop theorem. Taking logarithms, the contracted vertex exceeds the difference of the two-point functions by $C$: the relation of (iii) again, without the averages of $\lambda$ and $\nu$.
\end{enumerate}
\emph{Reading (argued), and what this does not give.} (v) is the one-loop form, on the Dirac line and at the level of the integrand, of the identity with one contracted leg that the abelian Ward pair becomes in the non-abelian theory: the abelian part closes on the self-energy as before, with the colour factor $C_{F} - \tfrac12 C$, and the term with the cubic vertex supplies the other $\tfrac12 C$ of the self-energy difference, shifted by $k$, plus a term proportional to the tree vertex with the logarithm $C$ of the ghost sector and a term that vanishes between the projectors of an on-shell line. That the last two terms are the one-loop functions of a ghost and a Dirac line of the full identity is not shown; no identity beyond the displayed one is claimed. Hypotheses (R) and (RD) are not derived; the existence of the interacting charge is not addressed; gauge parameters other than one, finite parts, chiral couplings (for which the stored results on chiral loops apply), masses that do not commute with the generators and scalar matter are not treated. Transport-absent: the statement and its proof are standard perturbation theory written with the Clifford product of the spacetime algebra, and use no result of the transport principle.

## technical
The stored one-loop result for the gauge field at gauge parameter one left out the Dirac line. With the same rules extended to external Dirac lines (Hypothesis (RD)), the self-energy and the vertex with one gauge quantum are three integrands written with the Clifford product: $\sigma$ (one gauge line, one Dirac line), $\lambda$ (the same with a vertex inserted) and $\nu$ (two gauge lines joined to the external quantum by the stored cubic vertex). The contractions $\sum e^{c}Xe_{c}$ by grade do the work of the usual trace identities.

The colour factors follow from the commutation relations alone: $-C_{F}$ for the self-energy, $-(C_{F} - \tfrac12 C)X_{a}$ and $-\tfrac12 C X_{a}$ for the two terms of the vertex. The averages over directions of the parts of degree $-4$ are $p - 4m$, $-h$ and $-3h$, exact on the 24 roots of $D_{4}$. So the logarithms are $F_{2} = C_{F}$ for the momentum term, $4C_{F}$ for the mass term and $FV = C_{F} + C$ for the vertex, and $FV - F_{2} = C$, equal to the stored $GhV - Gh_{2}$ and $V_{3} - G_{2}$: the third form of the one-loop relation between the renormalisation of the couplings. The running coefficient read from the Dirac vertex is the stored $-\tfrac{11}{3}C + \tfrac43 T$.

A second route gives the same difference without the vertex averages. Contracting the vertex integrand with the momentum of its gauge quantum, the line identity of the Dirac line and the stored line identity of the cubic vertex turn it, exactly and with the mass, into differences of self-energy integrands with total colour factor $C_{F}$, a term proportional to the tree vertex whose logarithm is $C$, and a term that vanishes between the projectors of an on-shell line.

The numbers are the known textbook values of this standard calculation; what is recorded is that they follow from the series' stored rules written in its algebra. The loop rules stay a hypothesis; nothing is said about the interacting charge. Transport-absent.

## lay
The series holds the first quantum corrections of its force fields under a named assumption about how to compute them. An earlier result worked out those corrections for the force field itself and found that two different ways of reading the strength of the force from them agree, as they must if there is only one strength. It left out the matter particle's own line.

This result does the matter line. The correction to the particle's motion and the correction to the way it emits a force quantum are computed with the series' own algebra, and their difference comes out as exactly the same number that the earlier result found twice. So there are now three readings of the strength of the force, and all three agree, whatever Dirac multiplet is used, coupled through its vector current, and whatever its mass. The numbers are the known textbook values of this standard calculation; what is recorded is that they follow from the series' stored rules written in its algebra. A second, independent way of getting the same number is included: an exact identity that says what happens to the emission correction when the emitted quantum is of the unphysical, pure-gauge kind.

The assumption about how to compute corrections is still an assumption, and the result does not show that the full interacting theory exists.

## one-liner
Given the covariant one-loop rules at gauge parameter one extended to a Dirac line (Hypothesis (RD), not derived), the Dirac self-energy has logarithms $F_{2} = C_{F}$ on the momentum term and $4C_{F}$ on the mass term and the vertex has $FV = (C_{F} - \tfrac12 C) + \tfrac32 C$, so $FV - F_{2} = C = GhV - Gh_{2} = V_{3} - G_{2}$ for every matter module with a scalar Casimir value and every mass, with the running coefficient $-\tfrac{11}{3}C + \tfrac43 T$ read from the Dirac vertex; and the vertex integrand contracted with its momentum is, exactly and with the mass, a sum of differences of self-energy integrands, the tree vertex times $C/(Q(\ell)Q(\ell - k))$, and a term that vanishes between on-shell projectors; no identity beyond these is claimed and the existence of the interacting charge is not addressed.
