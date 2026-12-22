---
id: synthesis.helicity-three-halves-gauge-freedom-on-the-frozen-point-connection-is-the-vacuum-field-equation
kind: claim
version: 1
title: 'Helicity 3/2 on the frozen-point connection: gauge freedom is the vacuum equation'
status: proved
region: synthesis
subject: einstein
tags: [curvature-and-field-equations, gauge-fields, frozen-point, conformal-spinors]
proposed_by:
  kind: ai
  session: 2026-12-22-helicity-three-halves
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.6
  role: proposal, proof and drafting
  source: run 2026-12-22-helicity-three-halves
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses: []
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_pure_gauge_field_solves_exactly_when_the_vacuum_equation_holds
- kind: check
  ref: check.py::check_divergence_identity_gives_an_algebraic_constraint
- kind: check
  ref: check.py::check_two_parameter_family_of_first_order_operators_has_two_exceptional_ratios
- kind: check
  ref: check.py::check_a_null_stress_leaves_half_of_the_spinors_and_no_other_stress_does
- kind: check
  ref: check.py::check_the_tractor_connection_sees_the_cotton_term_only
- kind: check
  ref: check.py::check_with_a_compensator_every_field_is_admitted
lineage:
  motivated_by:
  - synthesis.field-space-premise-parallel-frozen-point
  - synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins
  - synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models
  - synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source
extraction:
  open_problem: op.einstein-from-the-field-theory
  note: >-
    Filed against op.einstein-from-the-field-theory. The two conditions that every stored route to the field
    equation still assumes are (Q') (the equation is affine in the curvature operator and of nothing else) and
    (C') (its source is the whole conserved stress of the matter). The question put was whether a field of
    helicity 3/2, whose gauge freedom is known to constrain the gravitational field it lives on, supplies them
    when it is coupled through the frozen-point connection. Answer: without matter it does, in the sense of
    clause (i): the vacuum equation with the frozen constant is equivalent to the gauge freedom, and neither
    linearity in the curvature nor the order of the equation is put in for the gravitational field (what is put
    in is a first-order equation for the new field). With matter it does not: by clause (ii) the bare field has
    no gauge freedom where the stress is not zero, and by clause (vi), once a compensating spinor restores the
    freedom, it is restored on every gravitational field whatever, so the freedom selects no source. (Q') and
    (C') are then moved into the choice of what multiplies the compensator. No premise of the store is saved
    and none is adopted. Kill conditions fixed before the computation and their outcomes: a torsion-free field
    on which clause (i) fails (none; proved); the coefficient of the compensator put in by hand (FIRED, clause
    (vi)); a functional of the gravitational field alone with derivatives of the curvature surviving on the
    compensated side (FIRED, Reading); a use of the frozen point beyond the textbook statement (FIRED for
    clauses (i) to (iv) and (vi); clause (v) is a comparison with the series' own transport, the tractor
    connection, which gives only the weaker Cotton condition); fewer
    hypotheses than the stored routes (NOT met with matter); a clash of the new field with stored content
    (Reading). The setting is self-contained: the formula for the field strength of the frozen-point
    connection and that of the tractor connection are stored results, rederived here in a line each and not
    pinned, so that no postulate enters the past cone. Prior art, not premises: H. A. Buchdahl 1958 and
    S. Deser and B. Zumino 1976 (the consistency of helicity 3/2 with Ricci-flatness; seen in the abstracts and
    introductions of later papers on 22 December 2026, the originals not read); R. Penrose 1991 (twistors as
    charges of helicity-3/2 fields on Ricci-flat fields; abstract read); P. K. Townsend 1977 (the term without
    derivatives and the cosmological constant; from memory); D. V. Volkov and V. A. Soroka 1973, S. Deser and
    B. Zumino 1977, S. Samuel and J. Wess 1983 (a compensating spinor and matter without supersymmetry; from
    memory, a 1996 abstract stating the last point read). Clauses (i), (ii) and (vi) are that mathematics
    written for the store's connection; clauses (iii) and (v) are elementary and were not looked for in the
    literature. Ledger: transport-absent for clauses (i) to (iv) and (vi), which are the textbook statement for
    the (anti-)de Sitter covariant derivative written in the store's notation; clause (v) concerns the
    transport's own connection and is negative.
---

## formal
\emph{Setting (self-contained).} $\Cl(2,4)$, with spacetime vectors those of $\Cl(1,3)$, signature $(+,-,-,-)$, and the null vectors $\nO$, $\nInf$ orthogonal to them, $\ip{\nO}{\nInf} = 1$. Let $(\hb, \Omega)$ be a twice continuously differentiable gravitational field on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), on its invertible region and with vanishing torsion; $g_{\mu} = \hb^{-1}(e_{\mu})$ and $g^{\mu} = \hb^{T}(e^{\mu})$ for a constant background frame $e_{\mu}$; $\mathcal{R}(B)$, $\mathcal{R}(a)$, $\mathcal{R}$ and $\mathcal{G}$ the curvature operator, its contractions and the Einstein map in the store's sign. Greek indices are summed. For a real number $\rho$ put $u = \nInf - \rho\,\nO$, so $u^{2} = -2\rho$, and $\Lambda = 6\rho$. The \emph{frozen-point connection} is $A_{\rho}(a) = \Omega(a) - u \wedge \hb^{-1}(a)$, the gauge field that keeps $I_{\rho} = \nInf + \rho\,\nO$ parallel. It acts on fields $\chi$ with values in the conformal spinors $\CS = \Cl^{+}(2,4)P$, $P$ an idempotent (any nonzero left ideal will do), by left multiplication,
\[
\mathcal{D}_{\mu}\chi = \partial_{\mu}\chi + \tfrac12\,\Omega(e_{\mu})\chi - \tfrac12\,u\,g_{\mu}\,\chi .
\]
All $\chi$, $\Psi$, $\eta$ are twice continuously differentiable. A \emph{field of helicity three halves} is a one-form $\Psi$ with values in $\CS$, with components $\Psi_{\mu}$, and its operator is
\[
S[\Psi]^{\mu} = g^{\mu} \wedge g^{\nu} \wedge g^{\lambda}\,\mathcal{D}_{\nu}\Psi_{\lambda} ,
\]
with values in $\CSm$, the odd elements times $P$. The name is that of the massless field on the flat field with operator $g^{\mu} \wedge g^{\nu} \wedge g^{\lambda}\,\partial_{\nu}\Psi_{\lambda}$ and gauge freedom $\partial_{\mu}\chi$ (standard, from memory; not used). Here, at $\rho = 0$ too, $u = \nInf$ is not zero and the gauge freedom is $\mathcal{D}_{\mu}\chi$, not $\partial_{\mu}\chi$. \emph{Gauge freedom} (GF) is the statement that $\Psi_{\mu} = \mathcal{D}_{\mu}\chi$ solves $S[\Psi] = 0$ for every $\chi$; as $S$ is linear, it says that $\Psi \mapsto \Psi + \mathcal{D}\chi$ carries solutions to solutions.
\begin{enumerate}
\item[(i)] \emph{(Gauge freedom is the vacuum equation; proved.)} For every such field, every $\rho$ and every $\chi$,
\[
S[\mathcal{D}\chi]^{\mu} = -\tfrac12\,\bigl(\mathcal{G}(g^{\mu}) + \Lambda\,g^{\mu}\bigr)\chi .
\]
Hence (GF) holds on a region if and only if $\mathcal{G}(a) + \Lambda a = 0$ there for every $a$: the field equation without matter, with the constant $\Lambda = 6\rho$ of the frozen point.
\item[(ii)] \emph{(The constraint; proved.)} For every $\Psi$, with $\widehat{\mathcal{D}}_{\mu}S^{\mu} = \det(\hb)\,\partial_{\mu}\bigl(\det(\hb)^{-1}S^{\mu}\bigr) + \tfrac12\,\Omega(e_{\mu})S^{\mu} + \tfrac12\,u\,g_{\mu}S^{\mu}$,
\[
\widehat{\mathcal{D}}_{\mu}S[\Psi]^{\mu} = -\tfrac12\,\bigl(\mathcal{G}(g^{\lambda}) + \Lambda\,g^{\lambda}\bigr)\Psi_{\lambda} .
\]
So where the field equation $\mathcal{G}(a) + \Lambda a = -8\pi G\,T(a)$ holds with $T \neq 0$, (GF) fails for the equation $S[\Psi] = 0$ (part of the freedom can remain, see (iv)), and the equation implies the algebraic constraint $T(g^{\lambda})\Psi_{\lambda} = 0$.
\item[(iii)] \emph{(Other first-order operators; proved.)} For real numbers $x$, $z$ (other covariant coefficients are not treated) let $S_{x,z}$ have $x\,g^{\mu} \wedge g^{\nu} \wedge g^{\lambda} + z\,g^{\mu} \cdot (g^{\nu} \wedge g^{\lambda})$ in place of the trivector. Then
\[
S_{x,z}[\mathcal{D}\chi]^{\mu} = \tfrac12(z - x)\,\bigl(\mathcal{R}(g^{\mu}) - \Lambda g^{\mu}\bigr)\chi + \tfrac{x}{4}\,(\mathcal{R} - 4\Lambda)\,g^{\mu}\chi .
\]
If $z \neq x$ and $z \neq -x$ this vanishes for every $\chi$ exactly when $\mathcal{R}(a) = \Lambda a$ for every $a$, which is the equation of (i). For $z = x \neq 0$ it is the scalar equation $\mathcal{R} = 4\Lambda$ only, and for $z = -x \neq 0$ the trace-free part $\mathcal{R}(a) = \tfrac14\mathcal{R}\,a$ only, which by the contracted identity is the equation of (i) with a constant not fixed (three times continuously differentiable fields). If a term $N^{\mu\lambda}\Psi_{\lambda}$ without derivatives, $N^{\mu\lambda}$ any elements built from the gravitational field, is added to $S_{x,z}$, then $\mathcal{D}\chi$ is a solution for every $\chi$ only if every $N^{\mu\lambda}$ acts as zero on $\CS$.
\item[(iv)] \emph{(Where half of the freedom is left; proved, pointwise.)} At a point where $\mathcal{G} + \Lambda \neq 0$, the values $\chi \neq 0$ with $(\mathcal{G}(a) + \Lambda a)\chi = 0$ for every $a$ exist if and only if $\mathcal{G}(a) + \Lambda a = c\,(a \cdot k)\,k$ with $k$ a nonzero null vector: the form of the stress of null dust along $k$, of either sign of the density. They are then the $\chi$ with $k\chi = 0$, half of $\CS$.
\item[(v)] \emph{(The tractor connection sees less; proved, for three times continuously differentiable fields.)} Put the tractor connection $\Omega_{T}(a) = \Omega(a) - \nInf \wedge \hb^{-1}(a) + \nO \wedge \Sch(\hb^{-1}(a))$ in place of $A_{\rho}$, in $\mathcal{D}$ and in $S$. With $C_{\nu\lambda} = D_{\nu}\,\Sch(g_{\lambda}) - D_{\lambda}\,\Sch(g_{\nu})$, the Cotton term,
\[
S_{T}[\mathcal{D}^{T}\chi]^{\mu} = -\tfrac14\,\nO\,B^{\mu}\chi, \qquad B^{\mu} = (g^{\mu} \cdot C_{\nu\lambda})\,g^{\nu} \wedge g^{\lambda} ,
\]
so the gauge freedom for $\Omega_{T}$ holds if and only if the Cotton term vanishes. It holds on every Einstein field, whatever its constant, and on every field with vanishing Weyl curvature, among them every Robertson-Walker field with any matter; it fixes neither a constant nor a source.
\item[(vi)] \emph{(With a compensator the freedom selects nothing; proved.)} Let $\eta$ be a second field with values in $\CS$ and $\tau$ a symmetric map of the vectors with vanishing divergence, and consider
\[
S[\Psi]^{\mu} = -\tfrac12\,\tau(g^{\mu})\,\eta .
\]
It is unchanged by $\Psi_{\mu} \mapsto \Psi_{\mu} + \mathcal{D}_{\mu}\chi$, $\eta \mapsto \eta + \chi$ for every $\chi$ if and only if $\mathcal{G}(a) + \Lambda a = \tau(a)$. Every three times continuously differentiable torsion-free field meets this with $\tau$ its own $\mathcal{G} + \Lambda$; the invariant equation is then $S[\Psi - \mathcal{D}\eta] = 0$. When $\tau = \mathcal{G} + \Lambda$, the divergence of (ii) of both sides gives $\tau(g^{\mu})(\mathcal{D}_{\mu}\eta - \Psi_{\mu}) = 0$ and nothing more; for another $\tau$ it gives $(\mathcal{G}(g^{\mu}) + \Lambda g^{\mu})\Psi_{\mu} = \tau(g^{\mu})\mathcal{D}_{\mu}\eta$.
\end{enumerate}
\emph{Reading (argued).} \emph{What is derived.} Without matter, on torsion-free fields and with the frozen-point connection of the field-space premise given, one further hypothesis, a field of helicity three halves with (GF), gives the field equation at every order in the field, with the constant of the frozen point; that the equation is of second order and linear in the curvature is a consequence of the first-order operator and of the curvature being the commutator of $\mathcal{D}$, and is not assumed. It is assumed instead that the new field has a first-order equation. The equation is the one that the stored gravitational action gives on the same connection (Theorem \claimref{synthesis.macdowell-mansouri-principle-fixes-the-trace-free-part}), so this is a second road to it from Premise \claimref{synthesis.field-space-premise-parallel-frozen-point}, not a road that avoids that premise: on the transport's own connection (v) the result fails, as the action's does there. \emph{What is not.} The fields of the series carry matter, and by (ii) (GF) is false on them. A compensator restores it on every field by (vi), so the statement that the source is the whole stress of the matter, condition (C$'$) of the open problem, becomes the statement that $\eta$ is multiplied by $-8\pi G\,T$. That coefficient follows if every kind of matter sees one frame and the frame it sees is $g_{\mu}$ displaced by a bilinear of $\eta$ and $\mathcal{D}_{\mu}\eta - 2\Psi_{\mu}$, which is the known non-linear coupling; it is a hypothesis of the same strength as the stored response of matter to its frame together with one frame for all matter. Nor is condition (Q$'$) obtained: a functional of the gravitational field alone, evaluated on the displaced frame, adds its own symmetric conserved map to $\tau$, so fourth-order and curvature-squared equations are admitted. A further hypothesis narrows this: if the compensator multiplies nothing where there is no matter, $\tau = 0$ wherever $T = 0$, then by (i) every region without matter obeys $\mathcal{G}(a) + \Lambda a = 0$, and models C and D below are excluded, since each has fields with a nonzero Einstein map where there is no matter. It does not fix $\tau$ where $T \neq 0$: unequal couplings, and terms built from the stress that vanish with it, remain. So part of (Q$'$) is traded for that hypothesis, (C$'$) is not obtained, and the number of hypotheses is not smaller. The other known way with matter, matter in multiplets whose own current of helicity three halves varies into the stress, is not examined; the series' content is not known to form such multiplets. Against the four models of Theorem \claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models}: all four are admitted by (vi) as equations when no such hypothesis is made; one displaced frame for all matter, with each stress defined as the response to that frame, excludes unequal couplings (model B) and nothing else; a scalar admixture (A) is admitted with the scalar counted as matter, and C and D with their extra terms on the compensated side. \emph{Cost.} The store holds a module of helicity three halves among those of every helicity (Theorem \claimref{synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source}) and no such field in its content. Populated, it would be a further species beside the sixteen components of a generation, and with matter it needs $\eta$ as another. Read as a test field, required to admit its gauge freedom and never populated, it costs no content and asks for a vacuum. \emph{Limits.} Torsion-free fields; one classical field, no bracket and no state; nothing is said of solutions, only of the invariance and of the constraint.

## technical
A one-form $\Psi$ with values in the conformal spinors has a first-order operator made of the trivector $g^{\mu} \wedge g^{\nu} \wedge g^{\lambda}$ and a covariant derivative. Taking that derivative from the frozen-point connection, the gauge field $\Omega - u \wedge \hb^{-1}$ that keeps $I_{\rho}$ parallel, the operator applied to a pure gauge field $\mathcal{D}\chi$ is half the trivector contracted with the field strength, and on torsion-free fields that contraction is exactly $-\tfrac12(\mathcal{G}(g^{\mu}) + 6\rho\,g^{\mu})\chi$. So the statement that pure gauge fields are solutions is the vacuum field equation with the constant of the frozen point, with no assumption on the form or the order of the gravitational field equation; the first-order operator, the gauge freedom $\mathcal{D}\chi$, vanishing torsion and the frozen-point connection are assumed. The same expression appears in the divergence of the operator, which on a field with matter becomes an algebraic constraint in place of the full gauge freedom.

The choice of operator hardly matters: in the two-parameter family of first-order operators with real coefficients, antisymmetric in the derivative and the form index, built from the frame (other covariant coefficients are not treated), all but two ratios give the same equation, one exceptional ratio giving its trace and the other its trace-free part, and no term without derivatives can be added while the gauge freedom is $\mathcal{D}\chi$. Where the stress is that of null dust along $k$, and only there, half of the freedom survives, the spinors annihilated by the null vector $k$. With the tractor connection in place of the frozen-point one the obstruction is the Cotton term alone, which vanishes on every Einstein field of any constant and on every Weyl-flat field with any matter: the transport's own connection does not give the field equation, and the connection of the field-space premise does.

With matter the route stops. A compensating spinor $\eta$ that shifts by $\chi$ restores the freedom, but on every torsion-free field: the invariant equation is $S[\Psi - \mathcal{D}\eta] = 0$, and the coefficient of $\eta$ is $\mathcal{G} + \Lambda$ whatever that is. That the coefficient is the stress of the matter has to be supplied, by a hypothesis about how matter sees its frame. So the two underived conditions of the open problem, linearity in the curvature and the whole stress as source, are obtained in vacuum and are moved, not removed, when there is matter. The consistency of helicity three halves with the vacuum equations is classical; the connection is the standard (anti-)de Sitter one; what is particular to the store is the comparison with the tractor connection and the ledger of what the route saves, which with matter is nothing. Ledger: transport-absent for all but the comparison, which is negative.

## lay
There is a kind of field, spinning faster than an electron's and slower than gravity's, that can only live peacefully on certain gravitational fields. It carries a built-in redundancy, a way of changing the description without changing the physics, and it is a classical fact that this redundancy survives only where Einstein's equations for empty space hold. This result works that fact out for the way gravity is described in the series. With the connection that the series' field-space premise uses, the one that keeps a chosen point fixed, the redundancy holds exactly when Einstein's empty-space equations hold, including the cosmological constant, whose value is read from the fixed point. The form of those equations is not assumed; what is assumed is the connection, which is already a premise of the series, and the simplest equation for the new field.

The catch is matter. Where there is matter the redundancy is lost. It can be restored by adding a companion field, but then it is restored for every gravitational field, sensible or not, and no longer picks out Einstein's equations: one has to say separately that matter is what the companion couples to. So the idea derives the equations of empty space from one new assumption added to that premise, and for space with matter it only moves the assumptions that were already there. The series' own transport connection, tried in the same role, gives a much weaker condition.

## one-liner
A one-form of conformal spinors on the frozen-point connection keeps its gauge freedom exactly where $\mathcal{G}(a) + 6\rho\,a = 0$; with matter that freedom fails, and a compensating spinor restores it on every field, so no source is selected.
