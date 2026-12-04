---
id: sheaf.tameness
kind: object
version: 2
title: Tameness
status: defined
region: sheaf
subject: walls
tags: [degenerate-algebras, tameness]
proposed_by:
  kind: extraction
  session: pilot-2026-10-20
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea, direction and review'
- name: Claude Fable 5
  role: mathematics and drafting
  source: authorship disclosure of T04, deposited version
- name: Leon Butler
  role: 'decision of 4 December 2026: tameness is a definition, with its scope'
  version: 2
  source: maintainer pass 2026-12-04
- name: Claude Fable 5.2
  role: maintainer pass, re-kinded from postulate to definition, counting-function convention and scope note added
  version: 2
  source: maintainer pass 2026-12-04
review: typed
locators:
  paper: T04
  number: Hyp 2.1
  label: hyp:tame
  line: 372
extraction:
  env: hypothesis
  context_refs:
  - sheaf.invariant-form-t3
  typing:
    by: ai-typing-pass
    note: "postulate with no derivation, so the context reference to the invariant-form lemma defining delta cannot be recorded as an edge; (T3) does depend on that lemma's definition"
  maintainer_pass_2026_12_04:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: >-
      Version 1 -> 2, at Leon's decision of 4 December 2026: re-kinded from a claim with status postulate to an
      object with status defined, the id kept (the folder moved from claims to objects); the three clauses are
      unchanged, and the statement gains the counting-function convention for (T3) and a scope note (neutral
      centres in; the charged centre counted in the background radius and the faces of the Kerr ring out). The
      results that assumed it now carry it under about. In T04 it is printed as Hypotheses 2.1.
---

## formal
\emph{Definition.} The pair $(M, G)$ is a \emph{tame corank-one degeneration} if:
\begin{enumerate}
\item[(T1)] $\Sig$ is a smooth closed hypersurface of $M$;
\item[(T2)] $G$ has corank exactly one at every point of $\Sig$, and the radical lines assemble into a smooth line subbundle $\shL \subset T^*M|_\Sig$, locally spanned by a covector field $k$;
\item[(T3)] (transversality) the degeneration is first-order: the canonical section $\delta$ of Lemma \claimref{sheaf.invariant-form-t3} is nowhere vanishing on $\Sig$.
\end{enumerate}
The same three clauses are read for a vector bundle with a symmetric form in place of $T^*M$ with $G$.

\emph{Convention (the counting function).} The order in (T3) is counted in a named defining function $s$ of $\Sig$ (a smooth function with $\Sig = \{s = 0\}$ and $ds \neq 0$ on $\Sig$), and the Gram matrices of $G$ are taken in frames in which their entries are smooth functions of $s$. In such a frame (T2) and (T3) together are equivalent to the determinant criterion: $\det G = 0$ and $\partial_{s}\det G \neq 0$ on $\Sig$. The criterion needs the Gram entries smooth in $s$ itself: $\begin{psmallmatrix} 0 & u \\ u & 0\end{psmallmatrix}$ with $s = u^{2}$ has entries smooth in $s^{1/2}$, determinant $-s$ with a simple zero in $s$, and corank two at $s = 0$ (Theorem \claimref{synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class}, clause (1)). At a boundary, where only the side $s \geq 0$ is given, the clauses are read one-sidedly (\emph{boundary-tame}); a boundary-tame degeneration whose Gram matrices extend smoothly across $s = 0$ is the physical side of a tame corank-one degeneration, with the same radical and transversality datum for every extension (the same theorem, clause (2)). A statement that a named degeneration is or is not tame names its module of frames and its counting function.

\emph{Scope.} This is a definition and not a premise: a result about tame corank-one degenerations is a statement about the pairs that satisfy (T1) to (T3), and it applies to a named degeneration only through a theorem that the degeneration satisfies them. Within the definition, counted in the background radius $r$ on the weighted module: the neutral centres, that is the Schwarzschild centre with a cosmological constant of either sign and with any smooth positive mass function in the Painlev\'e-Gullstrand class (Theorems \claimref{sheaf.schwarzschild-degeneration-boundary-tame} and \claimref{synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class}, clause (3)), each boundary-tame and tame on the double. Outside it: the charged centre counted in $r$, where the unweighted Killing-time entry is of order two and the determinant is $-r^{2}$ (Theorem \claimref{synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order}; counted in the dying entry $x = G(\dtS, \dtS)$ itself the same module is first order, with the other wall type $(0,3)\,|\,(0,4)$, which is not the wall of the neutral results); and the faces $\cos\psi = 0$ of the Kerr ring in its corank-one profile, where the Gram entries are smooth in the square root of the defining function, the determinant has a simple zero and the corank is two, the two open annuli between the faces being boundary-tame (Theorem \claimref{synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces}).

## technical
Definition. A pair $(M, G)$ is a tame corank-one degeneration if: (T1) the wall $\Sig$ is a smooth closed hypersurface of $M$; (T2) $G$ has corank exactly one at every point of $\Sig$, and the radical lines form a smooth line subbundle $\shL \subset T^*M|_\Sig$, locally spanned by a covector field $k$; and (T3) the degeneration is first order, meaning that the canonical transversality section $\delta$ is nowhere vanishing on $\Sig$.

Convention. First order is counted in a named defining function $s$ of the wall, in frames whose Gram entries are smooth in $s$. In such frames (T2) and (T3) say that $\det G$ has a simple zero in $s$ on the wall. Entries smooth only in $s^{1/2}$ are not enough: the block with zero diagonal and off-diagonal entry $u$, $s = u^{2}$, has determinant $-s$ and corank two at $s = 0$ (\claimref{synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class}, clause (1)). At a boundary the clauses are read one-sidedly (boundary-tame), and a boundary-tame degeneration with smoothly extendable Gram matrices is the physical side of a tame one (clause (2) there).

Scope. Tameness is a definition, not a premise; results about tame degenerations apply to a named degeneration through a theorem that it is tame. Tame, counted in the background radius $r$ on the weighted module: the neutral centres (the Schwarzschild centre, with a cosmological constant of either sign or a smooth positive mass function). Not tame: the charged centre counted in $r$ (order two; counted in the dying entry $G(\dtS, \dtS)$ itself it is first order with another wall type, \claimref{synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order}), and the faces of the Kerr ring in its corank-one profile (entries smooth in the square root, simple zero of the determinant, corank two, \claimref{synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces}).

## lay
This is the definition of the well-behaved way for a geometry to degenerate. The places where it degenerates must form a smooth closed wall, exactly one direction must lose its length at each point of the wall, and these directions must vary smoothly along it. In addition, the length must vanish at a linear rate as the wall is reached, not to higher order.

A rate is always measured against something, so the definition names the quantity that measures distance to the wall, and the numbers describing the geometry must vary smoothly in that quantity itself and not only in its square root. The definition is a description, not an assumption about nature: theorems about tame walls apply to a particular degeneration only once it has been shown to fit the description. The centre of a non-rotating uncharged black hole fits it, with or without a cosmological constant. The centre of a charged black hole, measured against the usual radius, does not, and neither do two faces of the ring of a rotating black hole.

## one-liner
Definition: a tame corank-one degeneration is one whose degeneracy locus is a smooth closed hypersurface carrying a smooth radical line bundle of corank exactly one, with first-order (transversal) degeneration counted in a named defining function in which the Gram entries are smooth.
