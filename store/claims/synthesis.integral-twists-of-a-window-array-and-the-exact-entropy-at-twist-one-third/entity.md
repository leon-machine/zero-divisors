---
id: synthesis.integral-twists-of-a-window-array-and-the-exact-entropy-at-twist-one-third
kind: claim
version: 1
title: 'Integral twists of a window array and the exact entropy at twist one third'
status: proved
region: synthesis
subject: thermality
tags: [thermal-premises, boundary-modes, mode-counting, classification]
proposed_by:
  kind: ai
  session: 2026-11-30-integral-twists
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-11-30-integral-twists
review: draft
derivations:
- name: main
  uses:
  - synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter@3
  - synthesis.thermal-test-on-the-ground-conic-holds-at-exactly-three-points@1
  - synthesis.imported-theta-function-identities@2
  - synthesis.residue-from-mode-entropy@6
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_integral_twists_are_five_and_three_of_them_have_a_real_self_dual_point
- kind: check
  ref: check.py::check_weber_forms_of_the_five_partition_functions_and_their_inversions
- kind: check
  ref: check.py::check_degree_three_theta_identity_by_a_sixth_turn_of_the_lattice
- kind: check
  ref: check.py::check_exact_value_at_twist_one_third
- kind: check
  ref: check.py::check_closed_forms_of_the_stored_numbers_at_twist_one_third
- kind: check
  ref: check.py::check_no_whole_number_of_bits_with_an_array_at_twist_one_third
- kind: check
  ref: check.py::check_pell_step_of_the_stored_chsh_records_is_the_square_of_the_same_unit
lineage:
  motivated_by:
  - synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter
  - synthesis.thermal-test-on-the-ground-conic-holds-at-exactly-three-points
  - synthesis.the-residue-requires-two-arrays-per-unit-on-average-and-fixes-no-grouping
extraction:
  open_problem: op.residue-killing-weights
  note: >-
    Filed against op.residue-killing-weights. WHAT IS STORED AND NOT CLAIMED HERE: the three arrays passing both energy tests, the
    invariance of the partition functions at twists one half and one third under an inversion of the window
    ratio (that at twist one quarter is not stored as an invariance and is proved here in one line), the lemma
    that such a fixed point passes the thermal test, and the absence of a fourth array (the two cited theorems). WHAT IS ADDED, at
    its size: (1) one exact value, the entropy at twist one third, which the cited theorem stores as an enclosure
    with "no closed form is claimed"; (2) one exclusion, by the linear independence of ln(1 + sqrt2) and ln 2;
    (3) one classification, the three arrays as the integral twists with a positive duality constant, together
    with the remark that the constant of any duality is forced to be -12 B_2(delta), so that the ground conic is
    the locus of possible self-dual points (the cited theorem verifies the conic point by point and does not say
    this), and the relations that replace the duality at twists 1/6 and 0. TESTS FIXED BEFORE COMPUTING, and
    their outcome. The exact value was to be dropped to "computed" if neither proof closed: it closed without a
    new import, by a degree-three theta identity proved here with a sixth of a turn of a lattice and the stored
    identities; Schlafli's modular equation of degree three, the shorter classical route, is not used and not
    needed. The consequence for the count unit was to be recorded as conditional if it needed the area law or a
    clause of (Q): it needs neither, but it needs hypothesis (B), which is entropy matching in other words, so
    it is recorded as conditional and the open problem's question is not answered. The link to the foundation
    was to stay a Reading unless a stored premise requires integrality: none does, so it is a Reading and the
    title names a classification, not a derivation. PRIOR ART, none of it a premise. Confirmed against a source in independent review on 30 November 2026
    (MathWorld, "Elliptic Lambda Function" and "Ramanujan g- and G-Functions"): the singular modulus
    k_6 = (2 - sqrt3)(sqrt3 - sqrt2) and the relation g_n^12 = k'^2/(2k), from which exact arithmetic gives
    g_6^12 = (1 + sqrt2)^2 and Weber's f_1(sqrt(-6))^6 = 4 + 2 sqrt2; the number c of the proof is k_6 and its
    formula Z^6 = (1 - c^2)/(2c) is that relation. Cited from memory and not read: H. Weber, Lehrbuch der
    Algebra, vol. III, 1908 (the tables of class invariants, discriminant -24); Ramanujan's class invariants
    g_n; Legendre's modular equation of degree three, of which the identity proved here is the theta form
    (sqrt(k l) + sqrt(k' l') = 1 after division by theta_3(s) theta_3(3s)); proofs of such identities by a turn
    of the lattice are believed standard (the Borweins' Pi and the AGM, 1987, is the place recalled,
    unverified); the restriction of the orders of a lattice rotation to 1, 2, 3, 4, 6 is the crystallographic
    restriction. The value is therefore classical; what is added to the store is its identification as the
    entropy of the stored array and a proof from the stored Fact. DECISIONS FOR THE MAINTAINER: (a)
    whether hypothesis (B), a whole number of bits per registered unit, is to be adopted as a named hypothesis
    or premise (a new postulate, the maintainer's to create) or left as the condition of a conditional
    statement; (b) whether clause (iii) of the cited theorem should be amended to point here for the closed
    form in place of "no closed form is claimed", and its one-liner's "about 0.2938" likewise; (c) whether the
    open problem's record should carry the sentence proposed with this result, and list this entity; (d) whether
    integrality of the window rotor on the frame of the foundation deserves a premise of its own: it would
    return the list that the parity clause of (Q) returns, and it is recorded only as a Reading; (e) whether
    the coincidence with the unit of the stored Pell records should be linked in the graph (no edge is drawn);
    (f) whether Weber's value or Schlafli's equation should be imported as a Fact for provenance, the proof here
    not needing either. Ledger: transport-absent (classical values of modular functions placed on the stored
    arrays; the rotor language is a description).
---

## formal
Notation and units as in Theorem \claimref{synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter} (the cited theorem): for $r > 0$ and $0 < \delta < 1$ the array of ratio $r$ and twist $\delta$ has weights $(\kappa/r)(k + \delta)$, $k \in \Z$, and $B_{2}(a) = a^{2} - a + \tfrac16$. Its partition function at the Hawking temperature, in the symmetric ordering, is that theorem's $\Phi_{\delta}$ at $\beta' = 2\pi$, as a function of the ratio:
\[
\Phi_{\delta}(r) = q^{B_{2}(\delta)/2}\prod_{k \ge 0}\bigl(1 + q^{k + \delta}\bigr)\bigl(1 + q^{k + 1 - \delta}\bigr), \qquad q = e^{-2\pi/r}
\]
(for $\delta = 0$ the same formula, the mode of weight zero giving a factor $2$). The ground test holds exactly on the conic $(\delta - \tfrac12)^{2} = (1 - r^{2})/12$, and the thermal test is $d\Phi_{\delta}/dr = 0$. Over one window, a Killing time $2\pi r/\kappa$, the flow turns the mode $k$ through the angle $2\pi(k + \delta)$ in the plane of the boundary modes' unit $J$ ($J^{2} = -1$), so it acts on every mode by one rotor, $R_{\delta} = e^{2\pi J\delta}$ or its reverse according to the orientation of the flow. Put $t_{\delta} = R_{\delta} + \rev{R_{\delta}} = 2\cos 2\pi\delta$ and call the twist \emph{integral} if $t_{\delta} \in \Z$, so that $R_{\delta}^{2} - t_{\delta}R_{\delta} + 1 = 0$ is a monic equation of degree two over $\Z$. (A rotor of finite order always satisfies some monic equation over $\Z$; the condition is the degree, the crystallographic restriction.) Weber's functions are used as real functions of $s > 0$: with $x = e^{-\pi s}$,
\[
f(s) = x^{-1/24}\prod_{n \ge 1}\bigl(1 + x^{2n-1}\bigr), \qquad f_{1}(s) = x^{-1/24}\prod_{n \ge 1}\bigl(1 - x^{2n-1}\bigr), \qquad f_{2}(s) = \sqrt2\,x^{1/12}\prod_{n \ge 1}\bigl(1 + x^{2n}\bigr).
\]
\begin{enumerate}
\item[(i)] \emph{(The integral twists; proved.)} Up to the mirror $\delta \mapsto 1 - \delta$ the integral twists are $\delta = \tfrac12, \tfrac13, \tfrac14, \tfrac16, 0$, with $t_{\delta} = -2, -1, 0, 1, 2$ and $R_{\delta}$ of order $2, 3, 4, 6, 1$. $R_{\delta}$ has integer components along $1$ and $J$ for $\delta = \tfrac12, \tfrac14, 0$ only; $R_{1/3} = \tfrac12(-1 + \sqrt3\,J)$ and $R_{1/6} = \tfrac12(1 + \sqrt3\,J)$ lie in $\Z + \Z R_{1/3}$. For the five twists
\[
\Phi_{1/2}(r) = f(r)^{2}, \qquad \Phi_{1/3}(r) = \frac{f_{1}(3r)}{f_{1}(r)}, \qquad \Phi_{1/4}(r) = f(2r), \qquad \Phi_{1/6}(r) = \frac{f(3r)}{f(r)}, \qquad \Phi_{0}(r) = f_{1}(r)^{2},
\]
that is $\Phi_{\delta}(r) = x^{-1/12}\prod_{n \ge 1}\bigl(1 - t_{\delta}x^{2n-1} + x^{4n-2}\bigr)$ with $x = e^{-\pi r}$: the factor of the $n$-th term of this product (a product in the inverted channel, not over the array's own modes, which are in $q = e^{-2\pi/r}$) is $(1 - R_{\delta}y)(1 - \rev{R_{\delta}}y)$, $y = x^{2n-1}$, with integer coefficients. The invariances $\Phi_{1/2}(1/r) = \Phi_{1/2}(r)$, $\Phi_{1/3}(2/(3r)) = \Phi_{1/3}(r)$, $\Phi_{1/4}(1/(4r)) = \Phi_{1/4}(r)$ follow. Those at twists $\tfrac12$ and $\tfrac13$ are stored (\claimref{synthesis.antiperiodic-array-against-the-light-ray-continuum-at-window-length-r}(i), and clause (ii) of the cited theorem) and are only rewritten here; that at twist $\tfrac14$ is not stored as an invariance (the cited theorem reaches the point $(\tfrac12, \tfrac14)$ through the product of the two halves) and is proved here from the inversion of $f$. At the other two twists there is no invariance:
\[
\Phi_{1/6}\bigl(\tfrac{1}{3r}\bigr)\,\Phi_{1/6}(r) = 1, \qquad \Phi_{0}(1/r) = f_{2}(r)^{2} \ne \Phi_{0}(r) \quad (r \ne 1).
\]
\item[(ii)] \emph{(The constant of a duality is the ground conic; proved.)} For every $0 \le \delta < 1$, $r\ln\Phi_{\delta}(r) \to -\pi B_{2}(\delta)$ as $r \to 0$ and $\ln\Phi_{\delta}(r)/r \to \pi/12$ as $r \to \infty$ (at $\delta = 0$ the mode of weight zero adds $\ln 2$ to $\ln\Phi$, which changes neither limit). Hence, if $\Phi_{\delta}(c/r) = \Phi_{\delta}(r)$ for all $r > 0$ with a constant $c > 0$, then
\[
c = -12B_{2}(\delta) = 1 - 12\bigl(\delta - \tfrac12\bigr)^{2},
\]
so $B_{2}(\delta) < 0$, the fixed point $r = \sqrt{c}$ is the point of the ground conic with twist $\delta$, and the thermal test holds there (the lemma in the proof of the cited theorem). The ground test therefore says that $r$ is the only window ratio at which the array's partition function can be self-dual. For the five integral twists $-12B_{2}(\delta) = 1, \tfrac23, \tfrac14, -\tfrac13, -2$: at twists $\tfrac16$ and $0$ no such duality exists, the conic has no point, and (i) gives what stands in its place.
\item[(iii)] \emph{(The classification; one direction proved here, the other stored.)} For $0 < \delta < 1$, an array of twist $\delta$ passes the ground test and the thermal test at some ratio $r$ if and only if its twist is integral and $B_{2}(\delta) < 0$; then $r = \sqrt{-12B_{2}(\delta)}$. ``If'' is proved here: by (i) the twist is $\tfrac12$, $\tfrac13$, $\tfrac14$ or a mirror, and clause (ii) of the cited theorem applies. ``Only if'' is Theorem \claimref{synthesis.thermal-test-on-the-ground-conic-holds-at-exactly-three-points}, which leaves those twists and no other, followed by inspection of the list. No argument is given that a passing array must have an integral twist, so the equivalence is the agreement of two finite lists, of which only the first direction has a mechanism (an integral twist gives a quotient of Weber's functions, and with it an inversion). Among the passing arrays $R_{\delta}$ has integer components along $1$ and $J$ exactly at twists $\tfrac12$, $\tfrac14$, $\tfrac34$: the arrays that pass with the parity clause of Premise (Q) (clause (iv) of the cited theorem).
\item[(iv)] \emph{(The exact entropy at twist one third; proved, given the imported theta identities.)}
\[
\Phi_{1/3}\bigl(\sqrt{2/3}\bigr)^{3} = 1 + \sqrt2 ,
\]
so the entropy at the Hawking temperature of the array at $(r, \delta) = (\sqrt{2/3}, \tfrac13)$, stored as a value in $(0.29379, 0.29380)$, is
\[
S_{1/3} = \tfrac13\ln\bigl(1 + \sqrt2\bigr) = 0.2937911\ldots
\]
Per thermal period of Killing time it is $\ln(1 + \sqrt2)/\sqrt6 = 0.35981\ldots$, and the number of such arrays carrying $\ln 2$ is $3\ln 2/\ln(1 + \sqrt2) = 2.35931\ldots$ (stored as values in $(0.3598, 0.3599)$ and $(2.35, 2.36)$). Equivalently $f_{1}(\sqrt6)^{6} = 4 + 2\sqrt2$ and $f_{1}(\sqrt{2/3})^{6} = 4 - 2\sqrt2$. The value is classical and is not new: it is Weber's class invariant $f_{1}(\tau)^{6} = 4 + 2\sqrt2$ at $\tau = I_{4}\sqrt6$ (discriminant $-24$), equivalently $\Phi_{1/3}(\sqrt{2/3}) = g_{6}^{2}$ with Ramanujan's class invariant $g_{6}^{12} = (1 + \sqrt2)^{2}$, and the number $c$ of the proof is the singular modulus $k_{6} = (2 - \sqrt3)(\sqrt3 - \sqrt2)$. What is done here is its identification as the entropy of the stored array and a proof of it from the stored Fact. The proof uses Fact \claimref{synthesis.imported-theta-function-identities}, clauses (a) to (d), and one identity proved here: with $\vartheta_{j}(s)$ the functions of the Fact at $\tau = I_{4}s$, $s > 0$,
\[
\vartheta_{3}(s)\vartheta_{3}(3s) = \vartheta_{4}(s)\vartheta_{4}(3s) + \vartheta_{2}(s)\vartheta_{2}(3s),
\]
by a sixth of a turn of the lattice of vectors $v = me_{1} + n\sqrt3\,e_{2}$, $Q(v) = m^{2} + 3n^{2}$.
\item[(v)] \emph{(No whole number of bits; proved.)} $\ln(1 + \sqrt2)$ and $\ln 2$ are linearly independent over $\Q$. Hence, for integers $n_{2}, n_{4}, n_{3} \ge 0$, the total entropy at the Hawking temperature of $n_{2}$ arrays at $(1, \tfrac12)$, $n_{4}$ arrays at $(\tfrac12, \tfrac14)$ or $(\tfrac12, \tfrac34)$ and $n_{3}$ arrays at $(\sqrt{2/3}, \tfrac13)$ or $(\sqrt{2/3}, \tfrac23)$, each in its Gibbs state,
\[
\Bigl(\frac{n_{2}}{2} + \frac{n_{4}}{4}\Bigr)\ln 2 + \frac{n_{3}}{3}\ln\bigl(1 + \sqrt2\bigr),
\]
is a rational multiple of $\ln 2$ only if $n_{3} = 0$, and equals $N\ln 2$ exactly when $n_{3} = 0$ and $2n_{2} + n_{4} = 4N$.
\end{enumerate}
\emph{Consequence for the count unit (conditional; it does not derive the unit).} Let (B) be the hypothesis that a registered unit is a finite set of arrays passing both energy tests whose entropy at the Hawking temperature is a whole number of bits, $N\ln 2$. Under the hypothesis (B), by (v), no unit contains an array at twist $\tfrac13$: the third slope $\beta c = 2\pi\sqrt{3/2}$ of the cited theorem is excluded without the parity clause, the particle-hole clause or the spacing of Premise (Q), and without the area law, and a unit of one bit is two arrays at twist $\tfrac12$, or one of them and two of its halves, or four halves. (B) is not a stored result. What is stored is that one ladder pair has capacity $\ln 2$, a maximum and not a thermal entropy (\claimref{synthesis.capacity-per-mode-independent-of-helicity}), and the registered residue $1/(4\ln 2)$, which is the calibration by the area law. Under the area-law hypothesis of Theorem \claimref{synthesis.residue-from-mode-entropy} with the units as the counted objects, so that the residue is $U/(4S)$ for $U$ units of total entropy $S$, a finite content of passing arrays grouped into $U$ units has the registered residue exactly when $n_{3} = 0$ and $2n_{2} + n_{4} = 4U$: the registered residue excludes the third slope for every grouping, which carries clause (ii) of \claimref{synthesis.the-residue-requires-two-arrays-per-unit-on-average-and-fixes-no-grouping} from the arrays of (Q) to the three slopes, still with the area law. In neither form is ``one unit is two arrays'' derived: (B) with $N = 1$ is entropy matching, the input of the open problem in other words, and even given it the unit is fixed only up to replacing an array by its two halves. The three slopes admitted by the energy equalities are narrowed to one family, on a hypothesis.

\emph{Reading (argued, not proved).} (a) \emph{Integrality and the foundation.} Premise (F3) (\claimref{synthesis.premise-superposition-over-the-integers}) gives the foundation's algebra integer coefficients, and in a plane with orthonormal generators the rotors with integer components are $\pm 1$, $\pm J$. Read on the window rotor this leaves the twists $0$, $\tfrac14$, $\tfrac12$, $\tfrac34$ and, with the ground test, the array of (Q) and its two halves, the list of the parity clause; the rotor at twist $\tfrac13$ needs $\sqrt3$ and is integral only on a lattice that has a sixth of a turn. No stored premise requires the window rotor of an array to be integral in either sense (the arrays are fibres of a continuum that already uses the completion, and the ratio $\sqrt{2/3}$ is itself irrational), so (i) and (iii) describe the three arrays and do not derive them from the foundation. A caution on (iii): the condition $B_{2}(\delta) < 0$ is only that the conic has a point, so the classification is the agreement of two lists of three elements under a definition of integrality chosen after the lists were known, which is thin evidence for any reading. (b) \emph{The unit.} $1 + \sqrt2$ is the fundamental unit of $\Z[\sqrt2]$. The Pell records of \claimref{synthesis.chsh-over-the-rationals-pure-states-on-a-circle-and-the-pell-records} are $x_{n} + Q_{n}\sqrt2 = (1 + \sqrt2)^{2n+1}$, and their recursion is multiplication by $(1 + \sqrt2)^{2} = \Phi_{1/3}(\sqrt{2/3})^{6}$. That is one group of units in two places; no map between the array and the CHSH setting is known and none is claimed. (c) Every value here is at the Hawking temperature and at the array's own self-dual ratio. Ledger: transport-absent.

## technical
The stored theorem found three arrays that match a light ray's window energies when the spacing is left free, at twists one half, one quarter and one third, each at the fixed point of an inversion of its partition function, and stored the entropy of the third only as a decimal enclosure. Three things are added, each small. First, a description: over one window the flow acts on all modes of an array by one rotor, and the twists for which twice its scalar part is an integer are five (rotors of order 1, 2, 3, 4, 6, the crystallographic list). For these the partition function is a quotient of Weber's functions; for three of them it is invariant under an inversion of the window ratio, for twist one sixth it is inverted, and for twist zero it goes to a different function. In general the constant of such an invariance, if there is one, is forced by the two ends of the partition function to be $-12B_{2}(\delta)$, which is the ground conic: the ground test says that the window sits at the only possible self-dual point, and the thermal test holds there by the stored lemma. An array passes both tests if and only if its twist is integral with a positive constant, where the forward direction is the stored exhaustion and has no mechanism. Second, a value: given the imported theta identities, the partition function at twist one third satisfies $\Phi^{3} = 1 + \sqrt2$ at its fixed point, so the entropy is $\tfrac13\ln(1 + \sqrt2)$. The value is a classical singular value (Weber's class invariant at discriminant $-24$, Ramanujan's $g_{6}^{12} = (1 + \sqrt2)^{2}$); what is new to the store is its place on the array and a proof from the stored identities, which adds a degree-three theta identity obtained from a sixth of a turn of a lattice, and reduces the six Weber values involved to a quadratic. Third, an exclusion: $\ln(1 + \sqrt2)$ and $\ln 2$ are independent over the rationals, so no collection of passing arrays that includes one at twist one third carries a whole number of bits, at the Hawking temperature, each at its own self-dual ratio. If a registered unit is assumed to carry a whole number of bits, the third slope drops out with no clause of (Q); under the area law the registered residue excludes it for every grouping. Neither statement derives the count unit, since the hypothesis is entropy matching in other words. That the foundation's integers select these twists is a reading: no stored premise requires it.

## lay
Earlier results found three special arrangements of modes on a black hole horizon whose energies balance, and for the third one the entropy was known only as a decimal, about $0.2938$. This result identifies it with a known classical number and proves that from identities the series already stores, given those identities: it is one third of the logarithm of $1 + \sqrt2$. It also notices what the three arrangements have in common. Each is labelled by a rotation, and for exactly five rotations the rotation fits on a grid; three of those five give the three arrangements. Why only these pass is not explained; the two lists simply agree. Finally, because $1 + \sqrt2$ and $2$ have no power in common, arrangements of the third kind can never add up to a whole number of bits. So if one assumes that the horizon's basic units hold whole bits, the third arrangement is ruled out and only the series' own arrangement and its halves remain. That assumption is not proved, so the question of how many arrangements make one unit stays open.

## one-liner
Given the imported theta identities, the array at twist $\tfrac13$ and ratio $\sqrt{2/3}$ has $\Phi^{3} = 1 + \sqrt2$, entropy $\tfrac13\ln(1 + \sqrt2)$ (a classical singular value, proved here from the stored identities); the arrays passing both energy tests are those whose window rotor has integer $R + \rev{R}$ and whose duality constant $-12B_{2}(\delta)$ is positive (one direction by the stored exhaustion only); and, since $\ln(1 + \sqrt2)$ and $\ln 2$ are independent over $\Q$, a unit assumed to carry a whole number of bits contains no array at twist $\tfrac13$, a conditional statement that does not derive the count unit.
