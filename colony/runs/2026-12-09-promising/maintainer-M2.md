# Maintainer M2 (gate lock 1), run 2026-12-09-promising: gauge fields and walls

Read: MAINTAINER.md, DECISIONS.md (D1 to D4), CONTRIBUTING.md, RUN.md, store/conventions.md (model, notation,
language, working with the store; the unit sections only as far as K and W need them), verify/RK.md, verify/RW.md
(RH.md and RU.md skimmed for anything touching K or W: nothing), findings/bridges.md, findings/fixes-KA/KB/WA/WB.md
(fixes-H*, fixes-U* not needed for M2), and the attackers' results, record proposals and maintainer lists in
attack-KA/KB/WA/WB.md. The nine new entities were not touched.

## Changes to the store

### 1. synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields (KF): version 5 -> 6 (D4)
- KB's patch (work/KB/patches/...) diffed against the store: version 5 + 1; the folder holds entity.md only, as
  stored (postulate, no check); credit entries (Leon Butler, decision D4; Claude Fable 5.2, drafting) and one
  amendments entry for version 6 (kind restatement; evidence names two checks of the chiral result, as other
  maintainer-applied postulate amendments do) present and well formed; all earlier credit, amendments and
  extraction entries kept. Applied. Old version saved at /home/claude/scratch/M2/KF-v5-entity.md.
- Two maintainer adjustments inside version 6: (a) the patch's extraction key `restatement_2026_12_09` with
  `by: run-2026-12-09-promising` renamed to `maintainer_pass_2026_12_09` / `by: maintainer-2026-12-09` (no run
  name in store text; the store has no `by: run-` entries); (b) KA's maintainer item 1 folded in: item (1) of
  "What of (K4) is covered" now says that at one loop and gauge parameter one the ghost loop cancels the cubic
  vertex's defect and the Slavnov-Taylor relation of the logarithms holds, for the expressions the covariant
  rules define and under a shift-invariant integration (self-energy theorem (ii), (iv), by claimref, no pin);
  "this checks the rules at one loop and does not derive them". A sentence (4) on this was added to the
  extraction note, and a credit entry (Claude Opus 5.5, maintainer pass, version 6, source maintainer pass
  2026-12-09). Nothing premised changes by (b).
- KB's two flagged points, judged against D4: (a) "colour covered" stated for colour taken alone, the charge of
  the whole algebra acting together (colour included) still premised: KEPT. D4 marks colour as covered by
  Hurth; the Hurth Fact is su(N) with vector-coupled Dirac fermions, which is colour alone, so claiming more
  would overstate the import. (b) (K4) reworded "as a formal series with the switching function kept, commutes
  with it up to divergence terms (the adiabatic limit is not asserted)": KEPT. Dropping the adiabatic limit
  forces this: exact commutation of the scattering operator with the charge is what holds only in the limit,
  and the reworded clause is the form in which the Hurth Fact holds. The premise is weaker, so restatement is
  the right kind.
- Gates: `tp.lint` 0 errors, 0 warnings (postulate: no check, so no runcheck/check4).
- holds_given of (KF): itself a postulate; no assumes edge changed.
- Dependants for the orchestrator (grep of the whole store; 36 entities name (KF)):
  - Pinned by assumes at @5, to be repinned to @6 (a restatement: each read against v6; none uses the adiabatic
    limit, each uses covariant lines and ghost loops inside loops, which v6 keeps):
    synthesis.electron-positron-to-muon-pairs-in-the-spacetime-algebra-lsz-tree-cross-section-and-one-loop-unitarity,
    synthesis.krein-quartet-drops-from-the-induced-einstein-hilbert-coefficient-only-under-a-regulator-that-treats-it-alike,
    synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt,
    synthesis.one-loop-qed-in-the-spacetime-algebra,
    synthesis.one-loop-running-coefficients-from-spacetime-algebra-spin-traces,
    synthesis.one-loop-self-energy-and-vertex-extend-with-the-ward-identity-holding-at-a-common-cut-off-length,
    synthesis.one-loop-vacuum-polarisation-extends-without-a-regulator-and-ward-preserving-extensions-differ-only-by-the-renormalisation-constants,
    synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch,
    synthesis.slot-module-makes-the-faces-separate-composites-and-leaves-the-generation-number-free,
    synthesis.two-loop-qed-in-the-spacetime-algebra-continued-in-dimension-gives-the-second-beta-coefficient.
  - Text that quotes (K4) or the adiabatic limit (all mentions or lineage, no change needed; what each quotes):
    krein-quartet-drops (above): "under clause (K4) the quartet has zero norm in the physical space" (reading,
      proof, coverage.yaml): the cohomology clause, unchanged;
    imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills: "Read against (K4): the
      charge of (K4) can be the free charge, and the scattering operator commutes with it up to divergence
      terms"; scope lists "the adiabatic limit" as not covered: now matches v6 exactly;
    yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level: "clause (K4)
      interacting part: ... the charge exists (the free one) and commutes with the scattering operator in the
      sense above" (up to divergences): consistent;
    one-loop-gauge-field-self-energy-...-slavnov-taylor-logarithms: "(R) ... is the part of clause (K4) of (KF)
      that stays premised": consistent;
    one-loop-self-energy-and-vertex-by-zero-momentum-subtraction-need-no-regulator-field: "(Cov) is clause (K4)":
      consistent;
    gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops: "the covariant-propagator part
      of clause (K4) ... is a consequence of (C)" for one photon line: consistent;
    positive-physical-space-is-a-rank-condition-...: "(K4): positivity of the physical space is the rank
      condition": consistent;
    free-krein-form-and-ghost-pair-forced-...; ghost-quanta-are-unnecessary-...; clifford-conjugation-is-the-
      twistor-adjoint-...: quote the free part of (K4) or say (K2) to (K4) are not derived: consistent;
    non-abelian-gauge-fixing-has-gribov-copies-...: "positivity under (K4) beyond perturbation theory cannot be
      had from a lattice BRST construction": consistent;
    note.synthesis.scope-of-the-quantum-field-theory-perturbative-on-a-classical-field: lists "the adiabatic limit
      of causal perturbation theory" among infrared items not controlled: consistent with v6;
    interacting-fields-of-causal-perturbation-theory-keep-the-spin-statistics-connection-at-even-ghost-number:
      "the interacting local algebras exist without the adiabatic limit" (Duetsch-Fredenhagen), not about (KF).
  - The open-problem record op.qft-non-abelian-gauge-fields quotes v5's list including "the adiabatic limit":
    replaced in the record text below.

### 2. synthesis.order-four-structure-on-real-projective-walls-and-the-signed-count-modulo-sixteen: 2 -> 3 (optional item)
- Reverse cross-citation of the stable-rungs result (bridge B7). Put in the proof of clause (v) as a dated
  remark ("a cross-reference, not used in this proof"): a right phase containing 2^{-1/2}(1 - B_1) gives the
  order-eight rotor lift order four on the halves of a left ideal of Cl(6,0), whose flat bundles give
  R^6 + 2L = R^2 + 6L over L^5(4) (stable-rungs (2), (3), by claimref); the phase is a right factor, not a lift
  to the spin group, so (v) stands. Proof-only change, so amendments kind correction ("a link"); credit entry
  (Claude Opus 5.5, maintainer pass, version 3, source maintainer pass 2026-12-09) and
  extraction.maintainer_pass_2026_12_09 added; check.py untouched. Old folder at /home/claude/scratch/M2/order-four-v2/.
- Gates: `tp.lint` 0 errors, 0 warnings; runcheck 3 of 3 PASS (check unchanged, so check4 not rerun).
- No entity pins it, so no repin. holds_given unchanged (no edge changed).

## Record text for M1 to apply (store/open_problems.yaml; statuses as proposed)

### op.qft-non-abelian-gauge-fields (status unchanged: partial)
`known`, two in-place edits of the current text:
- Replace "(computed, not stored), so the abelian argument does not extend to the stored non-abelian one-loop
  results." by "(now stored, clause (i) of the one-loop self-energy result below), so the abelian argument does
  not extend to the non-abelian loops; at one loop the ghost loop supplies what is missing (below)."
- Replace "what remains premised is the existence of the interacting charge with covariant gauge lines inside
  loops for the series' matter content (chiral couplings, the two doublets, gauge fields with matter on
  gravitational backgrounds, the adiabatic limit)." by "what remained premised at version 5 was the existence of
  the interacting charge with covariant gauge lines inside loops for the series' matter content (chiral
  couplings, the two doublets, gauge fields with matter on gravitational backgrounds, the adiabatic limit); see
  the entry of 9 December for version 6."
`known`, append:
"(9 December 2026, one loop in the ordinary covariant gauge.) For the one-loop expressions that the covariant
rules define at gauge parameter one (Hypothesis (R), the premised part of (K4)), with an integration invariant
under shifts and reflection of the loop momentum (Hypothesis (Sh), which dimensional continuation has and no
four-dimensional cut-off has on the one-line terms), the gauge-field two-point integrand contracted with its
momentum is a shift difference exactly when the ghost loop has the stored coupling and sign: the ghost loop
restores transversality. Its logarithm is $-\tfrac53 C + \tfrac43 T$ times the transverse form (gauge loop with
the quartic term $-\tfrac{19}{12}$ and $\tfrac{11}{6}$ on the two forms, ghost loop $-\tfrac{1}{12}$ and
$-\tfrac16$, a Dirac field coupled through a vector current $\tfrac43$ per unit index); the three-quantum, ghost
two-point and ghost-vertex logarithms are $-\tfrac23 C + \tfrac43 T$, $-\tfrac12 C$ and $\tfrac12 C$, so the
Slavnov-Taylor relation of the logarithms holds (both sides equal $C$, zero in the abelian case), and either
vertex gives the running coefficient $-\tfrac{11}{3}C + \tfrac43 T$ of the stored background-gauge result
(\claimref{synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms}).
Scope: massless gauge fields in unbroken directions, Dirac fields coupled through a vector current with one mass,
no scalars; the loop rules stay premised.
(9 December 2026, chiral couplings at first order.) For a Dirac line with chiral generators $V_{a} + A_{a}e$ ($e$
the vector of the odd extension) and a massive vector with its Goldstone mode, the Dirac sector of the
first-order coupling is a divergence under the free differential, on free solutions, exactly when the Goldstone
couplings are $\mu_{a}S_{a} = [M, V_{a}]$, $\mu_{a}P_{a} = \{M, A_{a}\}$: they are fixed by the masses, and a
massless gauge field must be vector-like on massive fields (necessity at points with coefficients in
$\mathrm{span}\{1, I_{5}\}$; real kinematics has no such point). On the stored generation the only
gauge-invariant mass form is the neutral singlet's square, no Dirac mass form is gauge invariant, the
colour-invariant ones are weak doublets of hypercharge $\pm\tfrac12$ (two of each), and a nonzero one is
annihilated by nine generators (colour and $T_{3} + Y$) when aligned and eight otherwise, so any Dirac mass forces
three massive vectors with Goldstone couplings fixed by the masses: the count $9 + 3$ of the stored quartet
result, reached from the fermion side. At one loop the chiral Dirac loop contracted with its momentum is a shift
difference minus $8a^{2}m^{2}(k\cdot w)/(DD')$, transverse exactly when $am = 0$, the first-order condition again
(identity proved, reading argued)
(\claimref{synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields}).
So the stored vector-like theorem and the Hurth Fact reach, of the series' content, the colour sector with the
stored quarks taken alone, and nothing in the weak and hypercharge directions once a charged field has a mass;
there the chiral couplings and the scalar sector are one item. Standard physics in the store's variables
(Duetsch and Scharf, hep-th/9612091, section 5, looked up); transport-absent.
(9 December 2026, the anomaly recount; computed, not filed.) From the stored charges: $\mathrm{tr}\,X = 0$ for
all twelve generators, and $\mathrm{tr}(X\{Y, Z\}) = 0$ on all 1728 ordered triples of a basis of the
complexified gauge algebra, which covers $SU(3)^{3}$, $SU(3)^{2}U(1)$, $SU(2)^{2}U(1)$, $U(1)^{3}$ and every
mixed component; four left-handed weak doublets per generation (three colours of the quark doublet and the
lepton doublet), so the global $SU(2)$ count is even for every number of generations
(\claimref{synthesis.imported-witten-global-su2-anomaly}). The one-loop obstruction to the interacting charge
vanishes on the stored content, as clause (vi) of
\claimref{synthesis.triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-cancels-per-generation}
already says; that result does not state the global count, and its gauge-gravitational coefficient is a trace
count (no gauge-gravitational triangle is computed in the store).
(9 December 2026, version 6 of the Krein premise, Leon's decision.) Chiral couplings and the two doublets are one
item; the colour sector with the stored quarks, taken alone, is within the Hurth Fact, since colour annihilates
every Dirac mass form; the adiabatic limit is no longer asserted, (K4) stating the commutation with the
scattering operator as formal series with the switching function kept, up to divergence terms
(\claimref{synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields}). What stays premised: the
existence of the interacting charge in that formal sense, with covariant lines and ghost loops inside loops, for
the weak and hypercharge directions with their chiral couplings and the two doublets in the 't Hooft gauge (the
bosonic sectors with massive vectors, the couplings of the physical scalars, higher orders and loops are not
stored) and for the whole gauge algebra acting together, colour included; for gauge fields with matter on
gravitational backgrounds; and the Coulomb-gauge loop rules of the abelian comparison."
`attack` item 1, append: "(9 December 2026.) Left at one loop: the Dirac line's self-energy and vertex with a
gauge quantum ($Z_{1F}/Z_{2}$), a general gauge parameter, and the massive vectors with their Goldstone functions
in the 't Hooft-Feynman gauge. Left beyond: the weak and hypercharge directions with the two doublets beyond the
Dirac sector at first order, the whole algebra together, and gauge fields with matter on gravitational
backgrounds. Not imported, looked up by abstract only: Kraus, hep-th/9709154 (electroweak theory to all orders by
algebraic renormalisation; its hypotheses not read)."
`entities`, add: synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms,
synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields.

### op.qft-loops-and-renormalisation (status unchanged: partial)
`known`, append: "(9 December 2026.) The non-abelian one-loop two- and three-point logarithms in the ordinary
covariant gauge at gauge parameter one are computed exactly, as finite rational sums of averages over the 24
roots of $D_{4}$ (a design of strength five), with no regulator field, given Hypotheses (R) and (Sh); at $C = 0$
the two-point logarithm reproduces the stored $e^{2}/(12\pi^{2})$, a third route beside the regulator and the
extension routes
(\claimref{synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms}).
For chiral matter the Dirac loop with insertions $u(v + ae)$ falls short of transversality by
$-8a^{2}m^{2}(k\cdot w)/(DD')$
(\claimref{synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-massless-fields}, clause (iv));
and the one stored scheme that has (Sh) for the gauge loop is dimensional continuation, where chiral loops need
the stored finite counterterms
(\claimref{synthesis.chiral-abelian-loops-with-i4-as-the-bmhv-gamma5-need-finite-symmetry-restoring-counterterms})
(argued). The Krein premise no longer asserts the adiabatic limit (version 6)."
`entities`, add: synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms.

### op.charged-centre (D2; proposed status: settled, for Leon)
`known`: delete the sentence "The charge is a parameter of the field; no electromagnetic field is treated."
(now false), and append:
"(9 December 2026.) The parameter $q$ is $4\pi(e^{2} + g^{2})$ for the radial Maxwell field
$F = (e + Ig)\gamma_{1}\gamma_{0}/r^{2}$, whose stress is the only source. In the static gauge the rotation-gauge
field on the Killing-adapted frame, weighted by the radial proper distance $s$, tends to
$-p_{i}\,n^{-1}\gamma_{i}$ with $(p_{t}, p_{\theta}, p_{\varphi}) = (-\tfrac12, \tfrac12, \tfrac12)$ for every
$M$, $q$, $\Lambda$, and the residue squares to $-\tfrac14$ (half a unit rotation, where the neutral centre's is a
unit boost); among geometries in which every direction scales as a power of $s$, with a spacelike normal and a
normal-aligned Maxwell stress of positive energy density, these exponents are the only solution, $\sum p =
\tfrac12$, $\sum p^{2} = \tfrac34$, $8\pi\rho s^{2} = \tfrac14$ (a point, not a variety), and a timelike normal or
a tangential alignment admits none
(\claimref{synthesis.rotation-gauge-residue-at-a-charged-centre-and-its-relations-with-the-maxwell-stress}).
Killing-boundedness (coefficients smooth in the inverse length $\ell$ of the Killing field, bounded components in
the Killing-adapted coframe; a definition, not derived from the completion) selects the stored rain-bounded
module at the Schwarzschild centre and the first-order module at a charged centre, with Gram
$\operatorname{diag}(-\varepsilon, \varepsilon\ell^{2}, -1, -1)$; at a charged centre the wall is a
Killing-bounded wall of timelike type, of type $(0,3)\,|\,(0,4)$, a class named apart from the tame walls
(\claimref{sheaf.tameness} is not changed and its scope note stands: $\ell^{2}$ is a defining function there only
once the collar is smoothed in $\ell^{2}$), and it has a completion with that far side, signature $(2,4)$ on the
whole physical side exactly for $\varepsilon\mu\nu > 0$, the shadow wall on the far side and $(1,5)$ beyond
(\claimref{synthesis.killing-bounded-module-at-a-static-centre-wall-type-and-completion}). By Leon's decision of 9
December 2026 the charged centre is admitted as a wall of the series in this separate named class. Scope: for
$\Lambda = 0$ and $0 < q < M^{2}$ the collar is $0 < r < r_{-}$, wholly beyond the inner horizon, which the stored
Cauchy-horizon results treat as generically singular; the wall is reached only for exactly static fields, for
$q > M^{2}$ (no horizon) or for negative mass. Boundedness along radial null free fall does not select this module
(every $\ell$-smooth form is bounded along radial null tangents; argued), so null transport does not replace the
Killing condition; the scale slot of null tractor transport is affine and finite at the centre along radial
null free fall ($k\cdot\mathrm{Sch}(k) = 0$; argued, a remark in the residue result's proof)."
`attack`, replace both items by: "Follow-ups after the decision of 9 December 2026 (not part of the success
clause): a derivation of Killing-boundedness from the completion; the tractor-level limit with the trace-free
source; time-dependent charged fields (charged Vaidya), the Kerr ring and dyonic rotating fields; whether a Dirac
field at a timelike wall of type $(0,3)\,|\,(0,4)$ needs a boundary condition and whether the completion's sign
rule selects one."
`entities`, add both new ids.
Status: success clause MET, propose settled. Reason (one sentence): the Killing-bounded result admits the charged
centre as a wall of a stated type (a Killing-bounded wall of timelike type, $(0,3)\,|\,(0,4)$) with its completion
($(2,4)$ on the physical side for $\varepsilon\mu\nu > 0$, $(1,5)$ beyond the shadow wall), and Leon's D2 adopts
that class as the selection, which is exactly the first form of the success clause. Caveat for Leon: the
admission is as a class of its own, so the stored tame-wall theorems do not apply to it by citation, and for a
hole with $q < M^{2}$ the wall lies behind a generically singular surface.

### op.wall-class-invariant (status unchanged: reformulated)
`known`, append:
"(9 December 2026.) The construction of the indefinite side of the $L(4,1)$ result is general: with $s(\mathcal
L)$ the least $k$ such that $\mathcal L \oplus B$ is stably trivial for some bundle $B$ of rank $k - 1$,
$s(\mathcal L) \le k(\Sigma) \le \max(s(\mathcal L), p, \lfloor\dim\Sigma/2\rfloor + 1)$ on a side with $p$
positive directions, so $k(\Sigma) = s(\mathcal L)$ when $p \le s(\mathcal L)$ and $\dim\Sigma < 2s(\mathcal L)$,
given the imported connectivity of Stiefel manifolds; the dividing datum is $p$ against $k$, not definite against
indefinite. On $L^{5}(4)$ and $L^{7}(4)$ four copies of the dying line are stably trivial, by an explicit
isomorphism (Clifford multiplication by the position vector between the even and odd halves of a left ideal of
$\Cl(2N,0)$, the quarter turn's rotor twisted by a right phase; $\underline\R^{6} \oplus 2\mathcal L \cong
\underline\R^{2} \oplus 6\mathcal L$ on $L^{5}(4)$, $\underline\R^{12} \oplus 4\mathcal L \cong \underline\R^{8}
\oplus 8\mathcal L$ on $L^{7}(4)$), so $k(\Sigma) = 4$ on every side with $p \le 4$: the types $(1,5)$, $(2,4)$,
$(3,3)$, $(4,2)$ and $(1,7)$, $(2,6)$, $(3,5)$, $(4,4)$, for tame walls with cross-section exactly these lens
spaces, the dying line the sign line, in the stored orientation and on the stored background (G+); the lower
bound is as stored, on $L^{5}(4)$ given the spin class (hypothesis (L2)) and on $L^{7}(4)$ given the stored
K-ring; on $L^{7}(4)$ with $p = 5$ the new upper bound gives $4 \le k \le 5$. Against five, and six given the
imported theorem of Stolz (the flagged residue), on the definite sides
(\claimref{synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line}).
On these walls the count on sides with few positive directions is a function of the stable class of $\mathcal L$
($2(\mathcal L - 1) \neq 0$, stored; $4(\mathcal L - 1) = 0$, new), not of the cohomology ring data as such. Open:
the type $(5,1)$ on $L^{5}(4)$ (4 or 5), $p = 5$ on $L^{7}(4)$ (4 or 5), $p = 6, 7$ on $L^{7}(4)$ (4 to 6); the
value 6 on the definite side of $L^{7}(4)$ is neither confirmed nor refuted (the paper again not read). Argued,
not filed: on $L^{7}(4)$ the Steenrod-square obstruction to a five-component odd map vanishes, so the value 6
rests on the top-cell obstruction in $H^{7}(L^{7}(4); \pi_{6}(S^{4}))$ alone and a cup-two computation in the cell
model cannot decide it. The conjectured secondary obstruction $x \cup \rho(a)^{2}$ is a statement about definite
sides only: on $L^{5}(4)$ that class is not zero, yet four rungs complete every side with $p \le 4$."
`attack` item 5: replace "What remains: the indefinite sides of the $L^{5}(4)$ walls, where $k$ is $4$ or $5$
(whether four rungs suffice is an unstable question about a bundle of rank three, which $w_{1}$ does not fix);
the $L^{7}(4)$ walls, $4 \le k \le 6$, on the definite side $5$ or $6$ ($6$ by Stolz 1989 as prior art, not
derived), where a computation in the stored cell model needs a cup-two product;" by "What remains (9 December
2026): the sides with five or more positive directions that are not definite (type $(5,1)$ on $L^{5}(4)$, $4$ or
$5$; $p = 5$ on $L^{7}(4)$, $4$ or $5$; $p = 6, 7$ on $L^{7}(4)$, $4$ to $6$), an unstable comparison; the
definite side of $L^{7}(4)$, $5$ or $6$ ($6$ given Stolz, imported, the paper not read), which no Steenrod-square
computation decides (argued);" keeping the rest of the item, with "(definite sides)" added after "the conjectured
secondary obstruction $x \cup \rho(a)^{2}$ for $2a = \beta x$ on general walls".
`success` (optional sharpening, for the orchestrator to decide): append "On sides with few positive directions
the count is the stable codimension $s(\mathcal L)$: name the ring datum that computes $s(\mathcal L)$, or show
that it is not a function of the ring data."
`entities`, add: synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line.

### op.order-four-anomaly-and-sixteen (status unchanged: reformulated)
`known`, append one line: "(9 December 2026; computed, not filed.) With $X = 5 - 2N$ adjoined to the twelve
stored generators (inside $\uu(5)$), the mixed sums $\mathrm{tr}(X^{2}Y)$, $\mathrm{tr}(XY^{2})$,
$[SU(2)]^{2}X$, $[SU(3)]^{2}X$ vanish on the sixteen with the empty state as the neutral singlet, on fifteen, and
with the full state as the singlet, while $(\mathrm{tr}X, \mathrm{tr}X^{3})$ is $(0, 0)$, $(-5, -125)$ and
$(-10, -250)$ (the first two pairs and $-10$ are clause (vi) of
\claimref{synthesis.order-four-structure-on-real-projective-walls-and-the-signed-count-modulo-sixteen}): so the
triangle sums of a gauged $X$ fix both the sixteenth component and which neutral state is the singlet, while
with the twelve stored generators alone no perturbative or global condition distinguishes sixteen from fifteen."
Note for M1: the bridge report says "not stored: that the same sums separate the two halvings"; that is only
partly right, since the stored order-four result's clause (vi) already has the linear and cubic sums on sixteen
and fifteen and the linear sum with the full state. The new content is the vanishing mixed sums and the cube
$-250$; the line above is worded accordingly.

## Not done, and why
- KB maintainer items 3 and 4 (global count into the triangle result's clause (vi); a cross-reference from the
  vector-like theorem to the chiral case), KA item 2 (a sentence in the running-coefficient entity citing the
  ordinary-gauge route), WA items 3 and 4, WB items 2 and 3 (optional pointers in older entities): not in M2's
  brief; wording-level pointers, each would cost a version. Left for a later pass.
- WA's withdrawn item 2 (rewrite of sheaf.tameness's scope note): not done, by D2.
- No open_problems.yaml edit (M1 applies the text above). No git, no repin, no lock, no build.

## End check (layers 1 to 3)
`flock /tmp/gate-1.lock python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon`, run after
both changes above (and whatever M1 had applied by then): 0 errors, 8 warnings, 128 info. Full log:
/home/claude/scratch/M2/check123.log. No finding on either entity M2 touched. The warnings, all on this run's new
entities (final by the brief, so not edited here):
- W215 (proof never cites a pinned premise by claimref): chiral-couplings (Yang-Mills tree, field-level BRST of
  the two doublets, anomaly-freedom slot content); double-wedge (imported GTG dictionary); de Sitter static patch
  (three premises); one-loop self-energy (field-level BRST, ghost quanta, gauge change); and
  synthesis.h-e-on-the-eternal-hole-... (two-units), which is M1's patch.
- W222 (bare imaginary unit without outside_ga): chiral-couplings, rotation-gauge-residue, and M1's
  imported-physical-colour-angle patch.
- Stale pins are not layer 1-3 errors; the repins M2's changes need are the ten (KF)@5 assumes pins listed in
  section 1 (to @6). order-four v3 has no pinning dependant.
