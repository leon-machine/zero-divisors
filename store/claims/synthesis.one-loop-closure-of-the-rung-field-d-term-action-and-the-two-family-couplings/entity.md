---
id: synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings
kind: claim
version: 1
title: 'One-loop renormalisation of the rung field''s D-term action and the two family couplings'
status: proved
region: synthesis
subject: quantum-fields
tags: [symmetry-breaking, running-and-unification, mass-generation, undetermined-input]
proposed_by:
  kind: ai
  session: 2026-12-09-three-gaps
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-09-three-gaps
review: draft
about:
- obj.field-theory.single-algebra-field
derivations:
- name: main
  uses:
  - synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus@6
  - synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum@5
  - synthesis.rung-field-on-the-lift-locus@5
  - synthesis.rung-field-coupling-to-its-conjugate-is-the-second-family-matrix@4
  - synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch@5
  - synthesis.imported-general-quartic-running-and-two-doublet-renormalisation-group-equations@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_four_number_coupling_is_gauge_invariant_and_one_coupling_gives_the_mass_ratio_of_the_lift
- kind: check
  ref: check.py::check_scalar_and_gauge_loops_leave_the_d_term_surface
- kind: check
  ref: check.py::check_both_family_couplings_generate_the_odd_quartics_and_mix_the_two_kinetic_forms
- kind: check
  ref: check.py::check_at_the_d_term_point_both_couplings_tilt_the_stored_vacuum_and_one_coupling_does_not
lineage:
  motivated_by:
  - synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus
  - synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch
  - synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields
extraction:
  open_problem: op.qft-bosons-and-the-rung-field
  note: >-
    Filed against op.qft-bosons-and-the-rung-field, attack item one (the one-loop effective potential and the running
    of the linear field with a level). The stored running result gives the one-loop running of the ten quartics with
    the family coupling on the conjugate field alone; it is not evaluated on the D-term surface and it neglects the
    coupling on the field itself. This result does both. Kill condition registered before computing: the one-loop
    scalar sector needs a counterterm outside the stored D-term form, sharpened to the single number
    R = k1 + k2 + k3 + k10, zero on every D-term potential. It fired: beta_R is a positive definite form in
    (g^2, g'^2). A second condition, for the wider stored form (D-term plus W(N), k10, k8, k9 and the Hermitian
    kinetic term), fired exactly when both family couplings are nonzero: the odd quartics k4..k7 and a term in the
    bilinear kinetic form are then needed. For the question whether the stored structures fix the coupling pattern:
    gauge invariance leaves four numbers per family, the decided covariant completion two, and at the stored vacuum
    the two masses fix the two moduli; the phase of conj(y) ytilde is not fixed and is physical only relative to
    the terms fixing the phase of Q. The postulates of the past cone other than the Krein premise enter through the
    pins that define the rung field and its D-term action and are used by no clause. Prior art, standard and cited from
    memory: that the quartic relations of the supersymmetric two-doublet potential are not renormalisation-group
    invariant without the superpartners, and the leading-logarithm top correction to the light scalar's mass
    (Haber and Hempfling; Okada, Yamaguchi and Yanagida; Ellis, Ridolfi and Zwirner, 1991); that a two-doublet
    model whose doublets both couple to up-type and down-type fermions has no discrete symmetry and generates the
    quartics lambda_6, lambda_7 (Branco et al., Phys. Rept. 516, Section 5, the general model). No novelty is
    claimed; new to the store are the exact coefficients in the series' variables, the statement on the D-term
    surface, the closed forms with both couplings, the mixing of the Hermitian and bilinear forms, and the slope at
    the stored vacuum. The readings at the end of the proof (the D-term relation as a boundary condition at a scale
    near the second doublet; the size of the shift of Q at the vacuum against H^2) are argued and are not part of
    the statement. Decisions for the maintainer: (1) the result holds under the Krein premise for its gauge terms,
    as the pinned running result does, and no assumes edge was added here; (2) decided (9 December 2026): W'' (equivalently R) and k10 are recorded as forced counterterms of the one-loop
    scalar sector, and the matching-scale reading of m_h stays argued, with no premise; still open: that with
    both family couplings the branch k4 = .. = k7 = 0 of the stored running clause is not preserved; (3) the status of the exact value Q(c) = -H^2 at the vacuum
    under reading (3). Ledger: transport-absent.
---

## formal
Let $c = \sum_{a}(\alpha_{a}v_{a} + \beta_{a}w_{a})$ be the linear rung field of \claimref{synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum}, with coefficients in $\mathrm{span}\{1, I_{4}\}$ (the field theory's unit; a bar is $I_{4} \mapsto -I_{4}$), eight real components of kinetic coefficient one (the Hermitian kinetic term $\mathsf{N}(\partial c)$), $A = |\alpha|^{2}$, $B = |\beta|^{2}$, $Q = Q(c) = c^{2} = \alpha^{\mathsf T}\beta$, $\mathsf{N} = \tfrac12(A + B)$, $m = \tfrac12(A - B)$, and the ten-invariant quartic
\[
V = k_{1}A^{2} + k_{2}B^{2} + k_{3}AB + A(k_{4}\operatorname{Re}Q + k_{5}\operatorname{Im}Q) + B(k_{6}\operatorname{Re}Q + k_{7}\operatorname{Im}Q) + k_{8}\operatorname{Re}Q^{2} + k_{9}\operatorname{Im}Q^{2} + k_{10}|Q|^{2},
\]
with gauge couplings $g$, $g'$ of the slot generators $T_{j}$, $Y$. Write $\kappa = k_{8} + I_{4}k_{9}$, so that $k_{8}\operatorname{Re}Q^{2} + k_{9}\operatorname{Im}Q^{2} = \operatorname{Re}(\kappa\bar{Q}^{2})$, and $R = k_{1} + k_{2} + k_{3} + k_{10}$. The quartic part of the D-term potential of \claimref{synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus}, $\tfrac{g^{2}}{8}(\mathsf{N}^{2} - |Q|^{2}) + \tfrac{g'^{2}}{8}m^{2}$, is the \emph{D-term point} $k_{1} = k_{2} = \tfrac{1}{32}(g^{2} + g'^{2})$, $k_{3} = \tfrac{1}{16}(g^{2} - g'^{2})$, $k_{10} = -\tfrac18 g^{2}$, the other coefficients zero; the \emph{D-term surface} is the set of these potentials with the two strengths $\tfrac12 g^{2}$, $\tfrac12 g'^{2}$ replaced by any two numbers, and on it $R = 0$. One family of Weyl fields $q$ (weak doublet, hypercharge $\tfrac16$), $u^{c}$ ($-\tfrac23$), $d^{c}$ ($\tfrac13$), in three colours, is coupled by
\[
\epsilon(q,\ \alpha y_{u} + \bar\beta\tilde{y}_{u})\,u^{c} - \bigl(q\cdot(\beta y_{d} + \bar\alpha\tilde{y}_{d})\bigr)d^{c}, \qquad y_{u}, \tilde{y}_{u}, y_{d}, \tilde{y}_{d} \in \mathrm{span}\{1, I_{4}\},
\]
with $\epsilon(x, x') = x_{1}x'_{2} - x_{2}x'_{1}$; the covariant completion of \claimref{synthesis.rung-field-coupling-to-its-conjugate-is-the-second-family-matrix} is $y_{u} = y_{d} = y$ (the coupling on $c$) and $\tilde{y}_{u} = \tilde{y}_{d} = \tilde{y}$ (on $c^{*}$); put $S = |y|^{2} + |\tilde{y}|^{2}$ and $z = \bar{y}\tilde{y}$. Hypothesis (L): the one-loop running of the potential is given by the general formula of Fact \claimref{synthesis.imported-general-quartic-running-and-two-doublet-renormalisation-group-equations}(i) in the form used by \claimref{synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch}, $16\pi^{2}\beta_{V} = \tfrac12[\tr V''^{2} + 3\tr M_{V}^{4} - 2\tr(M_{F}M_{F}^{\dagger})^{2}] + \varphi\cdot\gamma\cdot\nabla V$, $\gamma = Y_{2} + 3\sum_{A}g_{A}^{2}t_{A}t_{A}$, its gauge terms (internal gauge lines in Landau gauge) under the Krein premise \claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields}. A dot is $16\pi^{2}\,d/d\ln\mu$.
\begin{enumerate}
\item[(i)] \emph{(The coupling pattern is free up to the masses; proved.)} The coupling is invariant under $T_{1}, T_{2}, T_{3}, Y$ for all four numbers. At a point with only rung-$4$ components its entries are $M_{u} = \alpha y_{u} + \bar\beta\tilde{y}_{u}$ and $M_{d} = \beta y_{d} + \bar\alpha\tilde{y}_{d}$. At the lift point $\alpha = (H^{2}/\lambda, 0)$, $\beta = (-\lambda, 0)$ of the stored vacuum, a covariant coupling with $\tilde{y} = 0$ has $|M_{u}|/|M_{d}| = H^{2}/\lambda^{2}$, and one with $y = 0$ has the inverse ratio; so for any other ratio of the two masses both $y$ and $\tilde{y}$ are nonzero. On the cone point ($H = 0$) the masses are $\lambda|\tilde{y}|$ and $\lambda|y|$: they fix the two moduli; the phase of $z$ is not fixed, and it is physical only relative to the terms that fix the phase of $Q$ ($k_{8}$, $k_{9}$, the coefficient of $\operatorname{Re}Q$, the constraint $Q = -H^{2}$): on the pure D-term a rephasing of $\alpha$, $\beta$ and of the fermions that keeps the covariant completion takes $z$ to $uvz$.
\item[(ii)] \emph{(The D-term surface is not preserved; proved given (L).)} At the D-term point, with the scalar and gauge loops alone,
\[
\dot{k}_{1} = \dot{k}_{2} = \tfrac18(g^{4} + g'^{4}), \qquad \dot{k}_{3} = \tfrac14(g^{4} - g^{2}g'^{2} + g'^{4}), \qquad \dot{k}_{10} = g^{4} + \tfrac54 g^{2}g'^{2}, \qquad \dot{k}_{4} = \dots = \dot{k}_{9} = 0,
\]
so that $\dot{R} = \tfrac32 g^{4} + g^{2}g'^{2} + \tfrac12 g'^{4}$, positive unless $g = g' = 0$: the running leaves the D-term surface whatever the running of $g$ and $g'$ and whatever the strengths of the two D-terms. With the covariant coupling, $\dot{R} = \tfrac32 g^{4} + g^{2}g'^{2} + \tfrac12 g'^{4} - 12S^{2} - 24|z|^{2}$ there, which vanishes only on the hypersurface $12S^{2} + 24|z|^{2} = \tfrac32 g^{4} + g^{2}g'^{2} + \tfrac12 g'^{4}$ of the couplings, so off it the surface is not preserved either. The scalar and gauge loops preserve the three-parameter family $k_{1} = k_{2}$, $k_{4} = \dots = k_{9} = 0$, that is $a\mathsf{N}^{2} + bm^{2} + k_{10}|Q|^{2}$, which contains the D-term surface as $a + k_{10} = 0$.
\item[(iii)] \emph{(Both couplings; proved given (L).)} With the covariant coupling, $Y_{2}(\varphi, \varphi) = 12S\mathsf{N} + 24\operatorname{Re}(z\bar{Q})$, and on $k_{4} = k_{5} = k_{6} = k_{7} = 0$, writing $\dot{k}^{0}$ for the stored scalar and gauge terms (clause (ii) of the running result at $y_{1} = y_{2} = 0$),
\begin{align*}
\dot{k}_{1,2} &= \dot{k}^{0}_{1,2} + 24Sk_{1,2} - 6(|y|^{4} + |\tilde{y}|^{4}),\\
\dot{k}_{3} &= \dot{k}^{0}_{3} + 24Sk_{3} - 24|z|^{2} - 12(|y|^{2} - |\tilde{y}|^{2})^{2},\\
\dot{k}_{10} &= \dot{k}^{0}_{10} + 24Sk_{10} - 24|z|^{2} + 12(|y|^{2} - |\tilde{y}|^{2})^{2},\\
\dot\kappa &= \dot\kappa^{0} + 24S\kappa - 24z^{2},\\
\dot{k}_{4} + I_{4}\dot{k}_{5} &= 24\bigl[(2k_{1} + k_{3} + k_{10} - S)z + \kappa\bar{z}\bigr], \qquad \dot{k}_{6} + I_{4}\dot{k}_{7} = 24\bigl[(2k_{2} + k_{3} + k_{10} - S)z + \kappa\bar{z}\bigr].
\end{align*}
On the D-term surface $2k_{1} + k_{3} + k_{10} = 0$ and $\kappa = 0$, so there $\dot{k}_{4} + I_{4}\dot{k}_{5} = \dot{k}_{6} + I_{4}\dot{k}_{7} = -24Sz$ and $\dot\kappa = -24z^{2}$: the odd quartics, and $k_{8}$, $k_{9}$, are generated exactly when $y\tilde{y} \ne 0$. With one of $y$, $\tilde{y}$ zero they are not, and the branch $k_{4} = \dots = k_{7} = 0$ is preserved (the stored case).
\item[(iv)] \emph{(Consequences at the stored vacuum; proved given (L).)} (a) At $\alpha = 0$, $\beta = (-\lambda, 0)$ the derivative of $16\pi^{2}\beta_{V}$ along $\alpha_{4} = \epsilon$, the normal pair, is $-\lambda^{3}\operatorname{Re}\bigl((\dot{k}_{6} + I_{4}\dot{k}_{7})\bar\epsilon\bigr)$, which on the D-term surface is $24S\lambda^{3}\operatorname{Re}(z\bar\epsilon)$: with both couplings the point $\alpha = 0$ is not a stationary point of the running potential, and for the pure D-term, whose normal pair is massless, no mass term balances the slope. (b) The form $Y_{2}$, which in (L) is the fermion-loop part of the logarithmic term proportional to the squared momentum in the scalar two-point function, is $12S$ times the Hermitian form $\mathsf{N}$ plus $24\operatorname{Re}(\bar{z}\,\cdot)$ of the bilinear form $Q$: the Hermitian kinetic term $\mathsf{N}(\partial c)$ is renormalised together with the gauge-invariant bilinear term $\operatorname{Re}(\bar{z}\,Q(\partial c))$, absent exactly when $y\tilde{y} = 0$. (c) Hence, by (i), whenever both the up-type and the down-type field of the family are massive at the stored vacuum with a ratio other than $H^{2}/\lambda^{2}$ or its inverse, the one-loop counterterms include $k_{4}, \dots, k_{7}$ and the bilinear kinetic term, which lie outside the stored form (D-term, $W(\mathsf{N})$, $k_{10}|Q + H^{2}|^{2}$, $k_{8}$, $k_{9}$, Hermitian kinetic term), in the series' variables; a change of doublet basis that removes the mixing does not preserve $Q(c)$.
\end{enumerate}

## technical
The rung field's D-term potential is, in the two-doublet reading, the potential whose quartic couplings are fixed by the gauge couplings; the stored tree masses $m_{h} = M_{Z}$, $m_{\pm} = M_{W}$ follow from it. The result evaluates the stored one-loop formula for the running of the potential (hypothesis (L), the imported general formula, with its gauge terms held under the Krein premise) on that potential, exactly. With scalar and gauge loops alone the combination $R = k_{1} + k_{2} + k_{3} + k_{10}$, which vanishes on every D-term potential, runs with $\tfrac32 g^{4} + g^{2}g'^{2} + \tfrac12 g'^{4}$ over $16\pi^{2}$, a positive form, so with those loops the D-term action is not closed under renormalisation (with the family coupling the same holds off one hypersurface of the couplings, clause (ii)); the smallest family that is closed under those loops has one more number, which the stored linear field already carries as $W''$ or $k_{10}$. So those terms are counterterms the theory needs (recorded as forced counterterms of the one-loop scalar sector), so the relation behind $m_{h} = M_{Z}$ is not preserved by the running: wherever it holds, the one-loop flow leaves it; the relation behind $m_{\pm} = M_{W}$ is discussed in the proof's readings only. The same number $R$ is the mean squared mass of the normal pair at the stored vacuum in units of $4\mathsf{N}^{*}$, so the pair, massless for the pure D-term, has a running mass at one loop (see the proof's readings, and \claimref{synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field}, \claimref{synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole}, where that pair's mass decides the mixing with the first-order gravitational field).

The coupling to a family is invariant for four independent numbers. The decided covariant completion leaves two, $y$ on the field and $\tilde{y}$ on its conjugate, and at the stored vacuum, where one doublet carries the whole vacuum value, each of the two masses needs its own coupling. With both present the Peccei-Quinn phase of one doublet is no longer a symmetry, and the fermion loop generates the four quartics odd in $Q$ with coefficient $-24Sz$ on the D-term surface, $S = |y|^{2} + |\tilde{y}|^{2}$, $z = \bar{y}\tilde{y}$, and mixes the Hermitian kinetic form with the bilinear one. The stored vacuum $\alpha = 0$ then has a slope along the normal pair, which is massless for the pure D-term. With one coupling none of this happens, which is the case the stored running treats.

The result is standard two-doublet physics in the series' variables and uses no transport structure. Readings that are argued and not proved (the D-term relation imposed at a matching scale as a source of the Higgs mass; the size of the induced shift of $Q$ at the vacuum against $H^{2}$) are in the proof's last paragraph.

## lay
The series' Higgs field comes with a specific rule for its self-interaction, tied to the strengths of the weak and electromagnetic forces. That rule predicts, before any quantum correction, a Higgs boson as heavy as the Z boson. This result asks whether the rule survives the first quantum correction. It uses the standard formula for that correction, taken from the literature and assumed for the series' field, not derived in the series. It does not: the correction produces a self-interaction of a shape the rule does not contain, so one extra adjustable number is needed, and the prediction of the Higgs mass becomes an input. The field as stored already has room for that number.

The second part concerns how the Higgs field gives mass to quarks. In the series' field, quarks of the up type and of the down type must couple in two different ways for both to be massive. When both ways are present, the first quantum correction produces further interaction terms, and a further term in the field's energy of motion, that the stored description leaves out. All of this is ordinary physics of models with two Higgs fields, computed exactly for the series' field.

## one-liner
Given the stored one-loop formula (gauge terms under the Krein premise): at the D-term point the scalar and gauge loops give $16\pi^{2}\dot{R} = \tfrac32 g^{4} + g^{2}g'^{2} + \tfrac12 g'^{4} > 0$ for $R = k_{1} + k_{2} + k_{3} + k_{10}$, zero on every D-term potential, so with those loops the D-term action is not closed and needs one more quartic ($W''$ or $k_{10}$), and the relation behind $m_{h} = M_{Z}$ is not preserved (with the family coupling, off one hypersurface of the couplings); the family coupling is gauge invariant for four numbers, and when both the coupling $y$ on $c$ and $\tilde{y}$ on $c^{*}$ are nonzero, as two massive sectors at the stored vacuum require, the odd quartics run with $-24(|y|^{2} + |\tilde{y}|^{2})\bar{y}\tilde{y}$ and the Hermitian kinetic form mixes with the bilinear one, outside the stored form.
