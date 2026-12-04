---
id: synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces
kind: claim
version: 1
title: 'Kerr ring in the corank-one profile: two tame annuli joined at corank-two faces'
status: proved
region: synthesis
subject: walls
tags: [tameness, kerr, degenerate-algebras, forcing-and-uniqueness]
proposed_by:
  kind: ai
  session: 2026-12-04-top-problems
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-04-top-problems
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.kerr-ring-blow-up-forced-cover-fixed-order@3
  - synthesis.kerr-ring-double-cover-data@3
  - synthesis.tameness-splits-regularity-and-order@4
  - synthesis.transverse-corank-two-walls-are-wild@3
  - synthesis.completion-recovers-the-real-clifford-algebras@2
  - sheaf.schwarzschild-degeneration-boundary-tame@6
  - sheaf.gauge-field-cometric@4
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_components_and_determinant_of_the_rescaled_cometric
- kind: check
  ref: check.py::check_corank_one_profile_is_tame_off_the_faces
- kind: check
  ref: check.py::check_corank_two_on_the_faces
- kind: check
  ref: check.py::check_weights_are_forced_on_a_grid
- kind: check
  ref: check.py::check_transverse_radical_is_present_without_the_field
- kind: check
  ref: check.py::check_zero_rotation_module_is_the_stored_schwarzschild_module
lineage:
  motivated_by:
  - sheaf.tameness
  - synthesis.kerr-ring-blow-up-forced-cover-fixed-order
  - sheaf.weights-are-forced-are-kasner-exponents
extraction:
  open_problem: op.kerr-ring
  note: >-
    Filed against op.kerr-ring as a test of Definition sheaf.tameness at the ring. The stored blow-up theorem
    (synthesis.kerr-ring-blow-up-forced-cover-fixed-order, clause 2) finds, in the class of diagonal rescalings
    of a smooth null frame on the double cover, the weights of the nondegenerate limit; this entry runs the
    same class for the corank-one limit, the regime in which the stored Schwarzschild centre is tame. Kill
    condition registered before computing: a corank-one limit that keeps the pulse, is of first order and has
    a radical named by the field. It FIRED in part, and the result is stated accordingly: such a limit exists,
    with the weights (1/2, 0, 0, 0), and it is tame on the exceptional set away from the two faces of the
    disc; it is not tame on the whole exceptional set, the corank being two on the faces. So the ring is
    neither a tame wall nor free of degeneration. This qualifies the argued sentence in the records of op.kerr-ring and
    op.eigenbundle-class-of-degenerations that the Kerr cometric does not degenerate at the ring: the sentence
    is about the cometric as it stands (determinant that of the flat product), which is equally true of the
    Schwarzschild cometric in the null gauge; degeneration is a property of a weighted module, and the
    sentence holds in the nondegenerate profile of the stored theorem and not in this one. What the result does NOT settle: whether any consumer of tameness (the degeneration
    sheaf, the one-sided completion, the exceptional algebra) extends over the faces, and no stored result
    applies one at the ring; weights that depend on the angle psi, modules that are not diagonal rescalings of
    a null frame; the connection, which the stored limit theorem treats; the meaning of the far sides. The
    statements on the sheet cos psi < 0 are on the manifold assembled from the derived metric's charts, as in
    the premises. Premises: the two Kerr-ring premises have sheaf.tameness in their past cone; since 4 December 2026 it is
    a definition, so nothing is held given it. The path is interior.unipotency-across-kerr-family ->
    interior.gauge-trajectory-unipotent-ray -> singularity.type-n-only-type-n, which pins
    sheaf.one-sided-completion and sheaf.localised-transport; the edge that brings it in is
    interior.gauge-trajectory-unipotent-ray -> singularity.type-n-only-type-n. That inheritance is through an
    edge, and neither the algebra of the null gauge field nor anything here uses a tame wall; unpinning is not
    possible without re-deriving H on the cover. The doubling result filed alongside
    (synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class) is cited in
    clauses (ii) and (iii) for the words boundary-tame and tame on the double and for the necessity of its
    smoothness clause; it is not a premise. No clause assumes tameness: Definition sheaf.tameness is the definition being tested, cited in
    the text and in lineage, so the result carries no assumes edge. No literature is used beyond the stored
    premises. Decisions for the maintainer: (1) whether the records of op.kerr-ring and
    op.eigenbundle-class-of-degenerations are amended to say so; (2) whether the
    edge from interior.gauge-trajectory-unipotent-ray to singularity.type-n-only-type-n, which makes every
    Kerr result hold given tameness, is wanted (moot: sheaf.tameness is a definition since 4 December 2026); (3)
    how the first-order condition at a boundary is to be stated once for the store. The reading that holds
    on the annuli and at the Schwarzschild centre is: some frame of the module, with transition smooth in the
    square root of the counting function and invertible at the boundary, has a Gram smooth in the counting
    function with a simple zero of the determinant. The weaker reading (entries smooth in the square root,
    determinant of first order in the counting function) is NOT to be adopted: the faces pass it with corank
    two. Which function counts (here rho; for a_l = 1/2 the same pattern holds one level up, first order in
    rho^2 on a different module) is the convention the store has to fix. Ledger: transport-absent; the statement is about a symmetric form on a module of covectors.
---

## formal
Let $a \neq 0$ and take the Kerr gauge field $\hb(b) = b + H\,(b \cdot k)\,k$ on flat spacetime (Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}), on the double cover of a neighbourhood of the ring with the coordinates $\rho = |z|$, $\psi = \arg z$ of Theorem \claimref{synthesis.kerr-ring-double-cover-data}, so that $H = M\cos\psi/\rho$, and the smooth $\eta$-null frame $(k, \ell, e_{1}, e_{2})$ of Theorem \claimref{synthesis.kerr-ring-blow-up-forced-cover-fixed-order}(1), $\eta(k,\ell) = 1$. Put $\sigma := 2M\cos\psi$ and $u := \rho^{1/2}$. As in clause (2) of that theorem, rescale the frame diagonally by $(\rho^{a_{k}}, \rho^{a_{\ell}}, \rho^{a_{1}}, \rho^{a_{2}})$ and read the derived cometric $G$ on it; equivalently, take the Gram matrix of $G$ on the rescaled dual covectors $(\rho^{a_{k}}k^{*}, \rho^{a_{\ell}}\ell^{*}, \rho^{a_{1}}e_{1}^{*}, \rho^{a_{2}}e_{2}^{*})$, where $k^{*} = \eta(\ell, \cdot)$ and $\ell^{*} = \eta(k, \cdot)$, the principal null covector. The exceptional set is $\{\rho = 0\}$, the ring times the circle of $\psi$ times time; its \emph{faces} are the two circles $\psi = \pm\pi/2$ (times the ring and time), where $\sigma = 0$.
\begin{enumerate}
\item[(i)] \emph{(Entries.)} The matrix has $kk$ entry $\sigma\rho^{2a_{k} - 1}$, $k\ell$ entry $\rho^{a_{k} + a_{\ell}}$, $\ell\ell$ entry $0$ identically ($G(\ell^{*}, \ell^{*}) = 0$: the principal null covector is null for the cometric at every point, whatever $H$), $e_{i}e_{i}$ entries $-\rho^{2a_{i}}$ and no others; its determinant is $-\rho^{2(a_{k} + a_{\ell} + a_{1} + a_{2})}$, which does not contain $M$.
\item[(ii)] \emph{(The corank-one profile.)} For the weights $(a_{k}, a_{\ell}, a_{1}, a_{2}) = (\tfrac12, 0, 0, 0)$ the matrix is
\[
\begin{pmatrix} \sigma & u \\ u & 0 \end{pmatrix} \oplus \operatorname{diag}(-1, -1),
\]
smooth in $(u, \psi)$ up to $u = 0$, of determinant $-\rho$. Where $\sigma \neq 0$, on the frame with $\ell^{*}$ replaced by $\ell^{*} - (u/\sigma)\,\rho^{1/2}k^{*}$ it is $\operatorname{diag}(\sigma, -\rho/\sigma, -1, -1)$, smooth in $\rho$ on a two-sided neighbourhood of $\rho = 0$: there the degeneration at the exceptional set is boundary-tame, and tame on the double (Definition \claimref{sheaf.tameness}; the words are those of Theorem \claimref{synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class}, whose Setting (B) and hypothesis (X) hold on each open annulus with $s = \rho$), in this precise sense: a frame of the module, with transition smooth in $u$ and invertible at $u = 0$, has a Gram matrix smooth in $\rho$ whose determinant has a simple zero in $\rho$. This is the situation at the stored Schwarzschild centre (Theorem \claimref{sheaf.schwarzschild-degeneration-boundary-tame}). The radical is spanned by the principal null covector $\ell^{*}$, and the dying entry is $-\rho/\sigma$. On the annulus $\cos\psi > 0$ the complement carries $\operatorname{diag}(\sigma, -1, -1)$, of signature $(1,2)$, and the far side has signature $(2,2)$, the type of the Schwarzschild centre with $2M\cos\psi$ in place of $2M$; on the annulus $\cos\psi < 0$ they are $(0,3)$ and $(0,4)$.
\item[(iii)] \emph{(The faces.)} On the faces the limit matrix at $\rho = 0$ is $0 \oplus 0 \oplus \operatorname{diag}(-1, -1)$, of corank two: (T2) fails there, and the exceptional set is not a tame wall. The dying entry $-\rho/\sigma$ of (ii) is unbounded near the faces at fixed $\rho > 0$ and has opposite signs on the two annuli. In the coordinate $u$ the determinant is $-u^{2}$. The determinant $-\rho$ of (ii) has a simple zero in $\rho$ on the faces too, where the corank is two: the determinant criterion of Theorem \claimref{synthesis.tameness-splits-regularity-and-order}(1), used here in its one-sided form, needs entries smooth in the function in which the zero is counted, and on the faces no frame of the module has entries smooth in $\rho$. So entries smooth in $u$ together with a first-order zero of the determinant in $\rho$ do not give tameness, and the smoothness clause of Setting (B) of Theorem \claimref{synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class} cannot be dropped from its clause (1); the faces are the example. At $M = 0$ (flat spacetime) $\sigma$ vanishes identically and the profile $(\tfrac12, 0, 0, 0)$ has corank two on the whole exceptional set, with the same determinant $-\rho$: the determinant is an identity of the weights, and the field enters through $\sigma$ alone. The corank-one degeneration on the annuli is present because of the pulse; the faces are where the weighted frame is left without it. The map $(\psi, u) \mapsto \begin{psmallmatrix} \sigma(\psi) & u \\ u & 0 \end{psmallmatrix}$ takes values in the plane of symmetric matrices with vanishing second diagonal entry, so the degeneration is not transverse at the faces in the sense of Theorem \claimref{synthesis.transverse-corank-two-walls-are-wild}: its corank-two locus has codimension two, not three.
\item[(iv)] \emph{(Forcing.)} Among the weights of the class, a finite limit that keeps the pulse (a nonzero $kk$ entry where $\sigma \neq 0$), has its radical in the null block off the faces and whose Schur complement on the radical vanishes at first order, counted in $\rho$, exists if and only if $(a_{k}, a_{\ell}) = (\tfrac12, 0)$ (with $a_{1} = a_{2} = 0$ for nonzero $e_{i}e_{i}$ entries). For $a_{\ell} > -\tfrac12$ other than $0$ the radical is the same and the order in $\rho$ is $1 + 2a_{\ell} \neq 1$. The corank-one limits that keep the pulse and whose radical is not in the null block have $a_{\ell} = -\tfrac12$ and exactly one $a_{i} > 0$: their radical is $e_{i}^{*}$, their dying entry $-\rho^{2a_{i}}$ does not contain $H$, and the same degeneration is present for $M = 0$, on flat spacetime.
\item[(v)] \emph{(Zero rotation.)} For the Schwarzschild field in the same gauge, $k = e_{t} - e_{r}$, $H = M/r$, the weights $(\tfrac12, 0, 0, 0)$ in $r$ give the stored module: $r^{1/2}k^{*}$ and $\ell^{*}$ are combinations of $\rho_{\shW} = r^{1/2}dr$ and the Painlev\'e-Gullstrand time covector of Theorem \claimref{sheaf.schwarzschild-degeneration-boundary-tame} with coefficients smooth in $r^{1/2}$ and transition determinant $-1$, also at $r = 0$. So (ii) is that theorem carried to the ring by the null frame, with $M\cos\psi$ in the place of the mass.
\end{enumerate}
All clauses are proved, given the two stored Kerr-ring theorems for the frame and for $H$; the statements on the annulus $\cos\psi < 0$ and on the cover as a whole are read on the manifold assembled from the derived metric's charts, as in those theorems. The two stored Kerr-ring theorems have Definition \claimref{sheaf.tameness} in their past, through interior.unipotency-across-kerr-family, interior.gauge-trajectory-unipotent-ray and singularity.type-n-only-type-n (which pins the one-sided completion and the localised transport); it is a definition, not a premise, and no clause here uses a tame wall.

## technical
The stored blow-up theorem for the Kerr ring rescales a smooth null frame $(k, \ell, e_{1}, e_{2})$ on the double cover by powers of the cover's radial coordinate $\rho$ and finds the weights $(\tfrac12, -\tfrac12, 0, 0)$ at which the cometric $\eta^{-1} + 2H\,k \otimes k$, $H = M\cos\psi/\rho$, has a nondegenerate limit. The same class contains a corank-one profile. With the weights $(\tfrac12, 0, 0, 0)$ the null block of the rescaled cometric is $\begin{psmallmatrix} \sigma & u \\ u & 0 \end{psmallmatrix}$, $\sigma = 2M\cos\psi$, $u = \rho^{1/2}$, and the determinant is $-\rho$. Where $\sigma \neq 0$ a change of frame smooth in $u$ diagonalises it to $\operatorname{diag}(\sigma, -\rho/\sigma, -1, -1)$, a Gram matrix smooth in $\rho$ with a simple zero of the determinant: the degeneration at $\rho = 0$ is boundary-tame, and tame on the double, as at the Schwarzschild centre, and its radical is the principal null covector $\eta(k, \cdot)$. On the sheet $\cos\psi > 0$ it has the Schwarzschild type, quotient signature $(1,2)$ and far side $(2,2)$, with $M\cos\psi$ in place of the mass; on the sheet $\cos\psi < 0$ it has the type of a negative mass, $(0,3)$ and $(0,4)$. At zero rotation the weighted module is the stored Schwarzschild module.

The two annuli do not make a tame wall. On the faces of the disc, $\cos\psi = 0$, the pulse vanishes and the limit matrix has corank two; the dying entry is unbounded there and changes sign across them. The corank-two locus has codimension two and the degeneration is not transverse there, so it is not of the stable kind of the stored result on transverse corank-two points either. At flat spacetime the same weights give corank two everywhere, with the same determinant, so the determinant alone says nothing; the field enters through $\sigma$. The weights are forced, the order being counted in $\rho$: keeping the pulse, a radical in the null block and first order in $\rho$ single out $(\tfrac12, 0)$; the remaining corank-one limits kill a transverse spacelike direction, do not involve the field, and are present on flat spacetime.

## lay
The series proves many results for tame walls, places where a geometry loses exactly one direction, gently, along a smooth surface. For the simplest black hole the centre is such a wall. A rotating black hole has, in place of a central point, a ring. This result asks whether the ring is a tame wall.

It is not, but it is close to one in an exact sense. Seen with the same magnification that makes the simple black hole's centre tame, the neighbourhood of the ring is a thin tube around it. Going once around the tube one crosses two sheets of the geometry: on one the ring looks like a black hole of positive mass, on the other like one of negative mass, with a strength that fades to zero as the boundary between the sheets is approached. On each sheet separately the tube is a tame wall, of the same kind as the simple black hole's centre on the first sheet. On the two seams where the sheets meet, two directions are lost at once, and the rule that exactly one direction is lost fails.

So the ring is two tame walls of opposite kinds glued along two seams where tameness fails. No result of the series applies its tame-wall theorems at the ring, so nothing stored is affected; but an earlier remark in the records, that the geometry does not degenerate at the ring at all, holds at one magnification and not at the one used for the non-rotating hole.

## one-liner
On the double cover of the Kerr ring, rescaling the stored null frame by $(\rho^{1/2}, 1, 1, 1)$ gives the cometric the null block $\begin{psmallmatrix} \sigma & \rho^{1/2} \\ \rho^{1/2} & 0\end{psmallmatrix}$, $\sigma = 2M\cos\psi$, of determinant $-\rho$: off the faces $\cos\psi = 0$ it is boundary-tame, and tame on the double (a frame of the module has a Gram smooth in $\rho$ with a simple zero of the determinant), with radical the principal null covector and dying entry $-\rho/\sigma$, of Schwarzschild type for $\cos\psi > 0$ and of negative-mass type for $\cos\psi < 0$, and on the faces the corank is two, non-transversally, so the exceptional set is not a tame wall.
