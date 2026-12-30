# Conventions of the Physics Graph

Read this before working with the store. It says what the entities are, what
the links mean, which numbers the build computes for you, and the
conventions of notation and of the imaginary units that the texts assume.

## The model

- **Kinds.** `claim` (a result), `object` (a definition), `prediction` (with
  a kill condition), `question`, `note` (commentary: a `remark`, an `example`,
  or a `setting`, which is a run of a paper's own running text between its
  results). Nothing may use a note; notes `comments_on` the results they
  discuss.
- **Declared status.** Claims: `proved`, `imported` (from outside literature,
  with `imported_from`), `conjectured`, `refuted` (with `refuted_by`),
  `postulate` (taken as given: the series' hypotheses and premises).
  Predictions: `live`, `confirmed`, `killed`. Objects: `defined`.
- **Standard calculus in a proof.** A proved result may use a standard theorem of calculus that the store
  does not hold as an entry, for example Stokes' theorem, when its formal statement names it (Leon's
  decision, 30 December 2026). Anything beyond standard calculus needs a stored Fact or a named hypothesis.
- **Logical links.** A derivation lists `uses` (results it relies on) and
  `assumes` (postulates it takes as given). `about` points at definitions.
  Pinned links (`equivalent_to`, `contradicts`, `supports`, `tests`, `kills`,
  `specialises`) and lineage (`motivated_by`, `derived_from`, `supersedes`,
  `inverts`) are recorded too. A link is pinned to a version (`id@n`).
- **Derived by the build (never written by hand).** The *effective status*
  (a claim is as strong as its best derivation, a derivation as strong as its
  weakest premise), *holds given* (the postulates in a claim's past cone), the
  *ledger* (essential: needs the transport completion; convenient: also
  reachable by standard physics; absent: does not use it), *staleness* (a
  premise changed under a pinned link), the past and future *cones*, and the
  machine-check result (`pass-legacy` for tagged checks in the series' verify
  scripts, all run in exact rational arithmetic).
- **Subject and tags.** Each result has one `subject` (its home on the map,
  store/subjects.yaml) and up to four `tags` (cross-cutting themes,
  store/tags.yaml). A hypothesis tag marks results ABOUT a hypothesis; whether
  a result RESTS on one is its "holds given".
- **Ids.** An id's prefix is the region of the paper it came from
  (`singularity.*` from T05, `field-theory.*` from the note One Complex Unit;
  `list_papers` maps codes, titles and prefixes). It is not the subject: a T05
  result may live in the descent subject. Notes are `note.<region>.*`.
- **Evidence.** `pass-legacy`: tagged checks in a series verify script pass
  (exact arithmetic, run by the build). `proof-only`: the result is supported
  by its proof text alone (`checked_by: kind: proof`), not machine-checked.
  `none`: no evidence is declared (postulates, imports, predictions). A
  proof whose text only points to a verification run is reported by
  `get_proof` as a reference rather than proof text.
- **Predictions.** Their `effective_status` is their own (live, confirmed,
  killed); `basis_status` says how strongly the results they rest on hold.
- **Restatements.** A later paper often restates earlier results as a Fact
  ("Imported: ...", or a proof that says "Restated from"). The store keeps it
  as a proved claim that `uses` the originals; tools mark it
  `restates: [originals]` and each original `restated_by`. Count and rank
  with `exclude_restatements`, or read `future_cone_size_without_restatements`,
  when you want each result once.
- **Uncited premises.** `get_proof` reports premises a proof never cites with
  `\claimref`. Many papers cite by name or number in words, so this measures
  how tightly the links are drawn, not whether a proof is faulty.
- **Literal search.** `find_text` searches the LaTeX itself (formulas, exact
  phrases), including the papers' running text; `search_claims` ranks by
  meaning and words.
- **Same names.** The series reuses short names: (S) is T12's slot statistics
  and T14c's version carried to every tower; (U) is T14's equal rank-one
  eigenvalues and T14c's transposition rule (and the rate model's global
  purity in T05); (R) and (P) also recur: (P) is the univalence premise of T05 (`singularity.p-univalence`) and, in the
  entanglement results, positivity of values (`synthesis.premise-positivity-of-values`, which is not a
  foundation postulate); (R$_\Lambda$) is (R) transplanted to the cosmological horizon (`synthesis.r-lambda-regularity-cosmological-horizon`). `get_claim` lists a postulate's
  `namesakes`. Read the statement, not the letter.
  P1, P2 are T14's single frozen point and indifference
  (`dark-matter.p1-single-frozen-point`, `dark-matter.p2-indifference`); (P1), (P2) in the
  Kasner-exit results are hypotheses of those results (a contracting Kasner stage before the descent, and a rule
  carrying its state across); the premise entities that carried them from 1 November 2026 were retired on
  28 December 2026.
- **Contradictions.** A pinned `contradicts` between two proved results would
  make the store inconsistent (error E303). Between hypotheses (at least one
  side a postulate) it records that they cannot both hold, for example T14's
  Hypothesis (U) and T12's Premise (EW): the store stays consistent, and the
  error (E307) is on any result that rests on both.
- **Retired ids.** A merged duplicate is listed in store/tombstones.yaml with
  `replaced_by`; `get_claim` on a retired id names its replacement. The kept
  entity records the merge under `extraction.merged_from`.
- **Text levels.** Every result has `formal` (the paper's statement, in
  geometric algebra), `technical`, `lay` and `one-liner`. Proofs are LaTeX.
  `\claimref{id}` marks a reference to another entity.

## Notation

- The square of a vector is written $Q(v)$; $v^2 = Q(v)$.
  $Q(v)$ is for vectors; for other elements of scalar square write $\omega^2$.
- $\Cl(p,q)$ has $p$ generators of square $+1$ and $q$ of square $-1$;
  spacetime is $\Cl(1,3)$, signature $(+,-,-,-)$, and the completion is
  $\Cl(2,4)$, adding the hyperbolic plane spanned by $e_+, e_-$
  ($e_+^2 = 1$, $e_-^2 = -1$).
- *The frozen point's datum.* Results that involve the cosmological constant are stated over
  $\R$, where the completion (`synthesis.continuum-completion-premise`) makes $\Lambda/3 > 0$ a
  square. On a rational reading (the foundation's scalars before the completion) the datum is
  $H$, with $\Lambda = 3\varepsilon H^2$, $\varepsilon = \pm 1$ ($H'$ with $\Lambda = -3H'^2$ on the
  anti-de Sitter side): then every frozen-point construction is defined over $\Q$, and without
  it each needs $\Lambda/3$ to be a square (Leon's decision, 8 November 2026;
  `synthesis.frozen-point-datum-is-h`, which lists the affected results and the few that need
  more than $H$).
- The T01-derived regions write $\Cl^0(p,q)$ for the even subalgebra $\Cl^+(p,q)$; $\Cl^0$ for grade
  zero is the standard-algebra objects' usage.
- $\bar M_P = M_P/\sqrt{8\pi}$ (`quantity.reduced-planck-mass`); $M_P$ is the non-reduced mass.
- $n_0$ (`\nO`) and $n_\infty$ (`\nInf`) are the null vectors of the added
  plane; the point embedding is $X(x) = n_0 + x + \tfrac12 Q(x)\, n_\infty$ in
  T01. Several papers (T06, T09, T11, T16 and the pairing note) normalise
  $n_0\cdot n_\infty = +1$ and write $X(x) = n_0 + x - \tfrac12 Q(x)\, n_\infty$;
  both are consistent. T09's $n_0$ and $n_\infty$ are T01's $n_\infty$ and $n_0$
  (up to scale and sign), so T09 puts the $\pi$-plane at $E = -1/2$ where T12,
  its rungs note and the field-theory note put it at $E = +1$: read each
  paper's chirality halves in its own convention.
- *The frozen-point norm.* For $I_\Lambda = n_\infty + \tfrac{\Lambda}{6}n_0$,
  $Q(I_\Lambda) = \tfrac{\Lambda}{3}\,n_0\cdot n_\infty$: $+\Lambda/3$ in the $n_0\cdot n_\infty = +1$
  normalisation, $-\Lambda/3$ in T01's.
- T06's flat-model triples list the ($n_0$, $W$, $n_\infty$) components; the tractor splitting
  $\sigma n_\infty + \mu + \rho n_0$ has $(1,0,0) = n_\infty$.
- Macros are in store/notation.yaml (the `notation` tool returns them).
  Conformal spinors: `\CS` $= \mathbb{S}^{+}$ (the even half of the Dirac
  module `\Sp` of $\Cl(2,4)$, the minimal left ideal $\Cl^+(2,4)P$; the papers'
  twistor space), `\CSm` $= \mathbb{S}^{-}$ (the odd half; the papers' dual
  twistor space), `\PCS` its projective space, `\Som`, `\Spi` the two chiral
  halves at a point.
- *Chirality halves* (T12, T14): `\CS`, `\CSm`, the four-dimensional halves
  of the $\Cl(2,4)$ Dirac module (Fock-grade parity). *Chiral halves at a
  point*: `\Som`, `\Spi`, the two-dimensional spacetime halves that split
  `\CS`. The two names are for different splittings.
- *The boost bivector of a null generator* has two signs in the store: the
  light-ray results write $B = n\gamma_0$ (so $L_B = +1$ on the modes of
  $k = \gamma_0 + n$), the wedge-reflection results and the massless
  frequency-sign result write $B_k = \gamma_0 n = -B$ (so $L_{B_k} = -1$
  there). Both are consistent; check which one an entity uses before
  combining signs.
- Ladder pairs are normalised $\langle v, v^{*}\rangle = 1$ in T09's
  Clifford-side proposition and $kk^{*} + k^{*}k = 1$ elsewhere (T03, T04,
  T07, T16). T14's $W$ annihilates the vacuum where T09's and T12's $W$
  creates.
- *Ladder labelling.* On the radial atom $v$ annihilates ($N = v^*v$); on tower planes
  $v = \tfrac12(e + f)$ creates, so there $N_j - \tfrac12 = -K_j$.
- *Total parity.* Singularity entities write $\Gamma = \prod_k\sigma_k$, $\sigma_k = 2N_k - 1$;
  descent-lift entities $\Gamma_k = (-1)^{N_k} = -\sigma_k$; the totals differ by $(-1)^N$ and only
  $\operatorname{Ad}(\Gamma)$ is used.
- *The letter $J$.* $J$ is $e_2e_3$ (U2) unless the entity says otherwise at its first use; other
  uses: the Schouten trace (tractor and mass entities), the Hodge star (the duality result), a
  complex structure on a vector space (CPT, positive-energy, the Hermitian $J = I_7e_1e_+$), a map
  (`transport.totality`); $J_a$ are modular conjugations.

## The foundation

The graph rests on four foundation postulates, mathematical primitives of the whole graph rather
than premises of particular results (Leon's decisions, 7 and 8 November 2026): F1 the bit
(`synthesis.premise-the-bit`), F2 minimal non-commutativity
(`synthesis.premise-minimal-non-commutativity`), F3 superposition over the integers
(`synthesis.premise-superposition-over-the-integers`) and F4 the completion
(`synthesis.continuum-completion-premise`). Each is a postulate marked `foundation: true`;
F2, F3 and F4 are each `founded_on` the one before. A `founded_on` edge roots an entity in the
foundation: the integer and rational Clifford algebras rest on F3, the real ones and the roots of
the algebra core (its definitions and the core results that use nothing) on F4, so everything
built on the algebra core rests on the foundation. `founded_on` is a logical edge (it is drawn and
spreads through past cones) but a foundation postulate is never a condition: "holds given" lists
the other postulates only, and a result's foundation is reported separately ("rests on the
foundation", `rests_on_foundation` in the tools). The core is stated over the reals as written;
much of it holds over the rationals or any field of characteristic not two, which the individual
results say where it matters.

## The language: geometric algebra

The graph's language is real geometric algebra. Statements (`formal`, `technical`),
proofs and checks are written in it: checks import `GA.py` (E403), and statements and
proofs use the algebra's own objects rather than the usual stand-ins for them: no Pauli
or Dirac (gamma) matrices where the vectors of $\Cl(3,0)$ or $\Cl(1,3)$ do the work, no
complex numbers where a bivector or pseudoscalar squares to $-1$, no cross product where
the outer product (or its dual) does. Ordinary scalar mathematics is geometric algebra
already (grade 0) and needs nothing; so do the Gram matrix of a form, a mass matrix, and
components such as $F^{\mu\nu}$ or structure constants $\epsilon_{ijk}$, which the
algebra uses too.

Where geometric algebra is not the right language, the entity says so:

```yaml
outside_ga:
  kind: imported            # imported | complex-analysis | bridge | other
  why: the classification is quoted as its source states it
```

- `imported`: a result taken from elsewhere, stated in its source's language;
- `complex-analysis`: analytic continuation, contour arguments, Hilbert-space structure
  where some other stand-in remains (a bare $i$ never stays: the next section's unit
  principle writes every imaginary unit as a pseudoscalar);
- `bridge`: a result whose point is to connect geometric algebra with the standard
  formalism, such as a statement and its Dirac-matrix form side by side;
- `other`: anything else, with the reason judged in review.

The checks look for the unambiguous signs (Pauli or Dirac matrices named as such, a cross
product, $\mathbb{C}$, $\sqrt{-1}$, or a bare imaginary unit $i$ used as a number or a
complex structure rather than as an index) in a new or changed entity: E609 refuses a
contributor's that carries them without `outside_ga`; for a maintainer it is the warning
W222. A bare imaginary unit is flagged even when `outside_ga` is declared (7 November 2026:
the unit is always written as the pseudoscalar it stands for). The result's page shows the declaration. `python -m tp ga-report` lists the entities
already in the store that use such notation and declare nothing.

## The imaginary units

The store states results in real geometric algebra wherever the series
allows it. The field theory and the conformal spinors have two units,
deliberately distinct (the working note "One Complex Unit", 16 October 2026);
the unit principle below adds the units used where those two cannot act ($J$
on the radial atom, $I_5$ and $I_7$ for complexifications):

- **The field theory's unit is $I_4 = \gamma_0\gamma_1\gamma_2\gamma_3$.**
  $I_4^2 = -1$; it is central in the even spacetime algebra and commutes with
  every vector orthogonal to spacetime (the ascended plane, every tower plane,
  every tower mode operator); it anticommutes with the four spacetime vectors.
  Physical numbers are read in $\mathrm{span}\{1, I_4\} \cong \mathbb{C}$.
- **The conformal spinors' unit is right multiplication by
  $I_6 = I_4E$**, $E = e_+e_-$ (forced: it is the commutant of the conformal
  action). At a point $I_6 = +I_4$ on one chiral half and $-I_4$ on the other.
- Their relative sign carries T12's orientation bit, so they are never
  identified.
- A complexified plane orthogonal to spacetime is $H \oplus I_4H$. No
  pseudoscalar of $\Cl(2,4)$ commutes with the spacetime vectors, so
  $V_\mathbb{C}$, $\Cl(p,q)_\mathbb{C}$ and the Dirac module are complexified
  by the central pseudoscalar of the odd extension, $I_5$ or $I_7$ (U3 below).
- **The unit principle (Leon's rule, 7 November 2026: "Try to resolve all
  imaginary units").** No result writes a bare imaginary unit $i$ (or
  $\mathrm{i}$, $\sqrt{-1}$) in its formal, technical, lay or one-liner level
  or its proofs. A complex number must commute with everything it multiplies,
  so the unit is the pseudoscalar that commutes with every element the scalars
  act on. (U1) $I_4$, left on even values and the right unit $x \mapsto xI_4$
  on others, when the numbers multiply even elements, scalars, tower-plane
  elements or abstract spaces built from them: the field theory, the horizon's
  continuum modes, the Hadamard chain, the series' own mode and Fock spaces
  ($e^{-I_4Ht}$, $\Delta^{I_4t}$) and numbers in general; $\mathrm{span}\{1,
  I_4\}$ is the complex field and the default scalars of an abstract complex
  Hilbert space or matrix algebra, a qubit, a window, complex analysis of
  scalar functions, theta functions and modular forms (the point $\tau = I_4$,
  $q = e^{2\pi I_4\tau}$). A phase in a real two-plane is $e^{B\theta}$ with $B$
  the plane's unit bivector, and an imaginary rapidity is the rotation in the
  dual plane, $I_4B$. (U2) $J = e_2e_3$, the pseudoscalar of the plane
  orthogonal to the atom's plane, for the completed-pair atom and the boundary
  modes in the radial plane $\sigma = e_0e_1$: $J^2 = -1$, $J$ commutes with
  the atom, $J\sigma = +I_4$ (it is the even unit of the atom's quaternionic
  centraliser $\mathrm{span}\{1, J, \sigma e_2, \sigma e_3\}$; odd units such as
  $\sigma e_2$ also commute with the atom and are not identified with $J$); the phase flow is $\operatorname{Ad}(e^{JtK})$,
  $K = \sigma/2$, with $v \mapsto e^{-Jt}v$ and $v^* \mapsto e^{+Jt}v^*$, the
  rotor flow $e^{\lambda K}$ is its value at $t = -J\lambda$, the KMS
  relation is $\omega_\beta(x\,\tau_{J\beta}(y)) = \omega_\beta(yx)$ with
  $\tau_{J\beta} = \operatorname{Ad}(e^{-\beta K})$, and the modular flow of
  the Gibbs state is $\tau_{-\beta t}$; left $I_4$ is no scalar there,
  $(I_4v)(I_4w) = +vw$
  (`synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom`).
  The same $J$ is the unit on a tower level $\Cl(N, N{+}2)$ whenever the
  radial atom's modes are among the modes: the transverse plane is the level's
  anisotropic kernel, $\pm J$ is the only even unit of the commutant of the
  transport planes, and it is the unit of Hermitian boson fields built from the
  modes, $\phi = X + X^*$, $\pi = J(X^* - X)$, with phase circle $e^{\theta J}$
  (`synthesis.kernel-bivector-is-the-unit-of-hermitian-boson-fields-on-the-tower`);
  the level pseudoscalar is $I_n = \pm J\Gamma$, equal to $\pm J$ on each
  fermion-parity sector and not identified with it. The horizon's continuum
  modes keep $I_4$ (U1).
  (U3) The central pseudoscalar of the odd extension, where the unit must
  commute with every vector ($V_\mathbb{C}$, complex null vectors,
  $\Cl(p,q)_\mathbb{C}$, the Dirac module's complexification, tube points,
  $i0$ shifts): for $V$ of even dimension adjoin $e \perp V$ with
  $Q(e) = -I_V^2$; then $I_V e$ is central with square $-1$ and
  $\Cl(V \oplus \mathbb{R}e) = \Cl(V) \oplus \Cl(V)I_Ve$ is the
  complexification of $\Cl(V)$
  (`std-algebra.complexification-is-the-odd-extension`). Spacetime: $\Cl(2,3)$,
  unit $I_5 = I_4e$, so $e_2 + I_5e_3$ and $Q(y - y' - \epsilon I_5e_0)$, a
  number of $\mathrm{span}\{1, I_5\}$; conformal space: $\Cl(3,4)$, unit
  $I_7 = I_6e$, so $m = x + I_7y$. Through $\tfrac12(1 \pm e)$, $I_5$ acts as
  the right unit $\pm xI_4$ and $I_7$ as $\pm$ right multiplication by $I_6$:
  related with a sign, never identified. (U4) An imported Fact is restated in
  geometric algebra with the unit chosen by U1 to U3; the source's own form
  moves to `extraction.source_formal` (an existing one is kept) with the
  sentence "the source writes $i$ for <unit>"; the status stays imported and
  the declaration goes. (U5) A bridge result states the geometric-algebra side
  in its levels; a standard-formalism expression with $i$ either uses the unit
  by U1 to U3 (matrices with entries in $\mathrm{span}\{1, I_4\}$, the Dirac
  matrices with $i$ read as $I_5$) or moves to `extraction.source_formal`.
  (U6) An occurrence that cannot be resolved exactly, because the replacement
  would change what is claimed, stays, and the entity declares `outside_ga`
  with the precise reason; no statement is weakened or changed to remove an
  $i$. Two different units ($I_4$, $I_5$, $I_6$, $I_7$, $J$) are never
  identified: where two appear in one entity both are kept and the entity says
  which acts where. Index letters and Hamilton's named quaternion units are
  not imaginary units. The language check flags a bare $i$ in a new or changed
  entity that does not declare `outside_ga` (E609 for a contributor, W222 for
  a maintainer).
  The unit is named ("the unit $I_4$"), never equated with a bare $i$ ("$i = I_4$").
- *Slot module to channels.* The slot module's numbers are read in $\mathrm{span}\{1, I_4\}$ and the
  light-ray channels' in $\mathrm{span}\{1, J\}$, $J$ the tower's kernel unit; writing the gauge
  matrices on the channels matches $I_4 \leftrightarrow +J$ (Leon's decision, 8 November 2026). It is
  a matching on that one module, not an identification of the two units; the opposite matching is
  unitarily equivalent with every rotation weight reversed
  (`synthesis.light-ray-gauge-currents-of-a-generation-do-not-see-its-anomaly-cancellation`).
- *Gauge levels.* Levels of the gauge factors on the sixteen channels of a light ray are stated
  relative to the trace form of the five internal modes, in which $\mathfrak{su}(3)$, $\mathfrak{su}(2)$
  and hypercharge are all at level $4$; for the store's $Y$, $\mathrm{tr}\,\rho(Y)^{2} = 10/3$. An
  abelian level is never quoted without its normalisation (Leon's decision, 8 November 2026).
- *$I_6$ against $I_7$ on $\CS$.* In the T09 Fock model ($w_3 = b_3 + I_7b_4$, $I_7 = I_6e$),
  $I_6 = I_4E$ acts on $\CS$ as $+I_7$; the opposite orientation $a_1a_2b_1b_2b_3b_4$ acts as
  $-I_7$. A result using the mass-chart $I_6$ and the T09 scalar $I_7$ together names the
  orientation.
- *The tower complexification scalar.* In the tower limit the scalars are
  $\mathrm{span}\{1, 1\otimes I_4\}$, a formal unit in a tensor factor (the floors' odd extensions
  do not pass to the limit); for the physical ground it is not the ground's volume element
  $\gamma_0\gamma_1\gamma_2\gamma_3$. The symbol is written $1\otimes I_4$.
- **Where the unit stands (1 November 2026).** The field theory's unit is
  $I_4$ on even values. On anything else, in particular on a massive Dirac
  line, whose numerator $k + m$ is not even, it sits outside the Clifford
  product: it is the right unit $x \mapsto xI_4$, equivalently a coefficient
  collected in front of the product. Left multiplication by $I_4$ there flips
  the relative sign of $k$ and $m$ and leaves a non-transverse vacuum
  polarisation on massive loops
  (`synthesis.one-loop-qed-in-the-spacetime-algebra`, clause (5)); the right
  unit commutes with every left action, and left and right multiplication by
  $I_4$ agree only on even elements. $I_4$ keeps its three properties
  ($I_4^2 = -1$, commuting with every bivector, anticommuting with every
  vector) only in dimension $0 \bmod 4$
  (`synthesis.unit-i4-keeps-its-three-properties-only-in-dimension-zero-mod-four`),
  so a continuation in dimension keeps the right unit, not the left one.
  On a massive Dirac line the field theory's unit is the right unit $xI_4$; Hestenes' unit is the
  right factor $I\sigma_3 = \gamma_2\gamma_1$. On a left ideal they are one map (9 December 2026):
  with $q = \tfrac12(1 + \sigma_3)$ and $w = (1 + \gamma_0)q$, the bispinor form $\psi \mapsto \psi w$
  is a real-linear bijection of the even field onto the left ideal $\Cl(1,3)q$, commuting with every
  left multiplication, and $(\psi I\sigma_3)w = (\psi w)I_4$: on that ideal the right unit $xI_4$ of the
  stored bispinor kernels is right multiplication by $I\sigma_3$ on the even field, for every mass and
  with the sign of the stored Dirac line $S(k) = (k - m)^{-1}$; on the other ideal
  $\Cl(1,3)\tfrac12(1 - \sigma_3)$ it is minus it
  (`synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share` (iii)).
  Left $I_4$ is not that unit but a chirality-type element: $L_{I_4} = -\Gamma R_{I\sigma_3}$, and
  $\Gamma$ (like $I_4$) reverses the mass, so the classes of gauge-invariant states for the two units
  differ at every mass, a state invariant under the charge phase being $I_4$-invariant only if its
  symbol commutes with $\Gamma$ (the same result, (ii), (v); on massless modes
  `synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality` (ii)).
  *The massive Dirac field in the even form (Leon's decision, 4 December 2026).* For the
  massive Dirac field written as an even multivector field, $D\psi\,I\sigma_3 = m\psi e_0$
  (Hestenes' form), the complex unit is right multiplication by $I\sigma_3$, not $I_4$. Right
  $I\sigma_3$ commutes with the Dirac operator and the mass term and with every left action (rotors,
  the projectors of a null direction), so $\psi \mapsto \psi e^{I\sigma_3\theta}$ is a symmetry. On
  even values left and right multiplication by $I_4$ agree, and either maps solutions of mass $m$ to
  solutions of mass $-m$, so $\psi e^{I_4\theta}$ is not a symmetry for $m > 0$ (it is the chiral
  rotation). At $m = 0$ $I_4$ also serves. The computation is recorded with
  `synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit` (its
  extraction note, decision (3), recomputed in review; every map in that result is a left multiplication or a
  displacement, so it holds with either unit). The rule above for a massive Dirac line in a loop,
  the unit as a coefficient in front of the product with numerator $k + m$, concerns the numbers
  of amplitudes and is not changed by this decision. The stored results that read the numbers of the massive even
  field in $\mathrm{span}\{1, I_4\}$ were audited on 9 December 2026 and restated with right $I\sigma_3$ where the
  values of the field are concerned; no stored conclusion changed (`op.massive-dirac-unit-audit`).
- **Chiral loops (2 November 2026).** The chirality element of a chiral loop is
  $\gamma_5 = iI_4$: the $I_4$ is the four-dimensional pseudoscalar
  $\gamma_0\gamma_1\gamma_2\gamma_3$ acting by left multiplication inside the
  Clifford product (in a continuation in dimension, the Breitenlohner-Maison-'t
  Hooft-Veltman element, anticommuting with the four spacetime directions and
  commuting with the evanescent ones), and the $i$ is the field theory's unit,
  standing outside the product as the right unit, a coefficient collected in
  front. So $P_{R,L} = \tfrac12(1 \pm iI_4)$ with the unit outside, and the two
  are never merged into one left multiplication
  (`synthesis.chiral-abelian-loops-with-i4-as-the-bmhv-gamma5-need-finite-symmetry-restoring-counterterms`;
  the triangle anomaly, `synthesis.triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-cancels-per-generation`,
  reads the trace as $\mathrm{Tr}(\gamma_5X) = 4i\langle I_4X\rangle_0$, the unit in
  front). A
  vector-like loop has no $I_4$ at all.

Known limits of these conventions (recorded findings, not settled):

1. T05's atom is built in the spacetime radial plane $\sigma = e_0e_1$; $I_4$
   anticommutes with its mode operators, so "$I_4$ commutes with every mode"
   holds for tower planes, not for that atom. Its complex unit is the
   transverse bivector $J = e_2e_3 = I_4\sigma$, which commutes with the atom
   (`synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom`).
2. The boundary-mode algebra is defined over the complex numbers in the
   Hawking paper and as a real Clifford algebra (scalar centre) in the
   scrambling results; in the store its scalars are $\mathrm{span}\{1, J\}$
   for modes of the radial atom and $\mathrm{span}\{1, I_4\}$ otherwise.
3. T12's rungs note writes the Majorana generators $\gamma_{2i+1}$ with the
   opposite sign to T12's bidoublet and parity proofs; each is consistent
   within itself (the stored texts now carry $I_4$ for the unit).
4. The series calls two different flows "the boost flow": the real rotor
   flow $\exp(\lambda\sigma/2)$ of T05 and T08, which rescales the modes, and
   the phase flow $e^{-J\omega t}$ on the modes of T05 Thm 7.16 and T07, which
   T05 Prop 7.21 identifies as the Euclidean rotation. They share the
   generator $K = \sigma/2$ and are related by $\lambda = Jt$; the KMS and
   modular analysis uses the phase flow, the clock inventory and the
   scrambling law the rotor flow. The remark `note.decisions.two-boost-flows`
   states the distinction, and each result that speaks of the boost flow
   records which one it means under `extraction.flow_note` (rotor, phase, or
   both, with the reason). Which one is time is settled by
   `synthesis.phase-flow-is-time-rotor-flow-kms-continuation`: taking a time
   evolution to be a group of $*$-automorphisms preserving the states, the
   phase flow is the windows' time evolution and the rotor flow its KMS-strip
   continuation; real-time spreading for the scrambling law is left open.
5. "N" is the number of boundary modes in some T12 results and its square
   root in others; "empty conformal spinor" is a (1,0) doublet in T12 and the
   grade-zero singlet in T15.

## Gravity: Gauge Theory Gravity

- Gravity is stated in Gauge Theory Gravity: the background is flat spacetime, the vectors of
  $\Cl(1,3)$ with their fixed product; gravity is the pair of gauge fields $(\hb, \Omega)$;
  curvature is the field strength, $\mathcal{R}(B) = -R(\hb(B))$ in the store's sign; the metric
  $g(a,b) = \hb^{-1}(a)\cdot\hb^{-1}(b)$ is a derived reading, valid on the region where $\hb$
  is invertible. Definition: `obj.synthesis.gtg-flat-spacetime-gauge-fields`. Translation of
  curved-spacetime statements (physical vectors, Levi-Civita derivative, geodesics, Riemann,
  Ricci, Schouten, Weyl, Killing fields): `synthesis.imported-gtg-dictionary`; equivalence of the
  field equations: `singularity.imported-equivalence-einstein-equations`.
- "A curved spacetime with metric $g$" is written "a gravitational field $(\hb, \Omega)$ on flat
  spacetime whose derived metric is $g$"; a tensor expression stays only as a parenthetical
  reading.
- The series' $\hb$ is the map Lasenby, Doran and Gull (1998) write with an underbar; their
  overbarred map is the adjoint $\hb^{T}$. The sign of $\mathcal{R}$ is the store's curvature
  convention (de Sitter: $\Ric = \Lambda g$ in signature $(+,-,-,-)$, $\mathcal{R}(B) =
  \tfrac{\Lambda}{3}B$): the one sign flip against Doran and Lasenby (2003), ch. 14, and Lasenby,
  Doran and Gull, who write $R(\hb(B))$. A statement in their sign or in the round-sphere-positive
  one ($\Ric^{\circ} = -\Ric$) names it.
- The same holds in $d$ dimensions on flat $\R^{p,q}$ (the definition's $d$-dimensional clause).
  The tractor connection is, on flat spacetime, the $\Cl(2,4)$ gauge field
  $\Omega(a) - \nInf \wedge \hb^{-1}(a) + \nO \wedge \Sch(\hb^{-1}(a))$
  (`synthesis.gtg-tractor-gauge-field-reproduces-tractor-connection`). Connection values computed
  from Cartan forms are the right-action ones, the negative of the definition's $\Omega$ on vectors;
  results that set them beside a GTG formula say so.
- In the MacDowell-Mansouri blocks $R$ is the background field strength (literature sign,
  $-\mathcal{R}$) and $\mathcal{R}$ the store sign; an entity writing $F_W$ names which.
- Results that need more than one flat chart (closed or otherwise non-trivial topology, Euler
  characteristics of closed manifolds, second sheets and maximal extensions, conformal
  compactification) state their local content in this language and add a sentence beginning
  "Beyond one flat chart", naming the global ingredient; they carry the entry
  `beyond one flat chart: <ingredient>` under `extraction.flags`.

## Gravity and the graviton

Gravity in this series is the gauge field of Gauge Theory Gravity on flat spacetime. What the series holds about a
quantum of that field was decided in steps, on 10, 18 and 24 November 2026. The Decision of 24 November 2026 is the
current position. The earlier paragraphs are kept below it as dated history, each with what still stands of it and
what replaced the rest.

Decision (24 November 2026). Premise (TT) is adopted, by Leon's decision of that date
(`synthesis.premise-canonical-pair-on-the-two-null-directions`): at first order, at each nonzero null momentum, the
two transverse trace-free directions that the first-order equations of the gravitational gauge field leave free
carry a canonical pair on polynomials, one mode over $\mathrm{span}\{1, I_{4}\}$ per null momentum, as the stored
photon modes do (`field-theory.fock-space-maxwell-modes`). It has the photon's status: a pair on polynomials, not an
element of a floor of the tower, not derived from the tower. Its scope is first order only. This reverses the
sentence of 10 November 2026 that the series holds no quantum of the gravitational gauge field and posits none: from
24 November 2026 the series posits states on the two free directions at first order and nothing more (no quantised
geometry beyond first order, no element of the tower, no self-coupling). Grounds: the series requires no signal
outside the light cone (the Requirement of 18 November below); a field with no variables of its own fails that (the
stored lattice results); in the stored lattice model of the first-order field the field's own canonical variables
with a dressed detection meet it, which is sufficiency in a model, at first order. Limits: the premise is not shown
necessary, the other way named being the gravitational field as the response of the stored quantum fields, for which
the store holds no result; and one mass moved alone has no localised dressing (the dipole obstruction), whatever the
free part is made of. The premise selects no state. The registered entangling phase
(`pred.gravity-entangles-standard-phase`) is unchanged. The burst ratio of `pred.dimmed-evaporation-bursts` is $(2 +
g + o)/(1 + g)$; the prediction carries a proviso on the state of the pair near the hole, which the premise does not
address.

What the word graviton names (from 24 November 2026). Where stored text says graviton for a quantum of the
gravitational field, it names the mode of (TT) at first order: one mode over $\mathrm{span}\{1, I_{4}\}$ at each
nonzero null momentum, of helicity two, and nothing beyond first order. The three readings of 10 November stay for
the texts they were written for: a helicity-2 channel of the field, a counting convention, or prior art (the list,
grouped, is `note.synthesis.where-stored-text-names-a-graviton`). Processes at non-null momentum that their sources
describe as the exchange of a graviton use no state of that mode: there the first-order field is fixed by its source
(the Scope paragraph below). No stored result is to be read as resting on quantised geometry beyond first order, on
a self-coupling of the mode, or on a graviton that is an element of the tower.

Position of 10 November 2026 (history; its second sentence reversed and its last clause restated on 24 November
2026). The paragraph read: "Gravity in this series is the classical gauge field of Gauge Theory Gravity. The series
holds no quantum of that field: the graviton does not exist here. Where stored text says graviton it names a
helicity-2 channel of the classical field, a counting convention, or prior art; no stored result is to be read as
resting on a quantised gravitational field, and results that import such a process are flagged." As restated: the
field is the classical gauge field except that, at first order, its two free directions at null momentum carry
states, by Premise (TT); the sentence that the series holds no quantum of the field and that the graviton does not
exist here is reversed to that extent and no further; the three readings stay as said above; and no stored result is
to be read as resting on a quantised gravitational field beyond the mode of (TT) at first order. The flag on the
imported production rate was replaced on 18 November 2026 by the stored derivation of that rate from the operator
source, which uses no state of the field.

Scope of that position (18 November 2026; its two closing sentences restated on 24 November 2026). At first order
the field is fixed by its source at every non-null momentum, so processes there (the plasma's production of a
gravitationally coupled species among them) need no state of the field, given the operator source of that result,
(OS), which is kept as its hypothesis (a mean-field source gives no such process), and are stored as derived on that
hypothesis. This part stands. The paragraph closed, on 18 November: "What the series says of the two components at
null momentum that the source does not fix, and whether it requires its gravitational field to commute with matter
observables at spacelike separation, is not decided: open problem op.gravitational-field-at-null-momentum. Until it
is, no stored result is to be read as asserting or denying a free part of the field with states of its own." Both
questions are now decided, the requirement on 18 November (next paragraph) and the two components on 24 November
(the Decision above). As restated: at first order the two components at null momentum carry a canonical pair, by
Premise (TT); no result stored before 24 November 2026 rests on that free part (none assumes the premise), and a
text restated in its light says so with the date.

Requirement (18 November 2026; its closing sentence restated on 24 November 2026). The series requires that no
signal pass outside the light cone. So a gravitational field with no variables of its own, a field slaved to its
source, is not the full account of the field. This replaced the clause of the paragraph above that left the
requirement undecided. This part stands. The paragraph closed, on 18 November: "How the requirement is met is not
decided and stays open problem op.gravitational-field-at-null-momentum: no stored result is to be read as saying
that the two components at null momentum carry states or variables of their own, that the field has a quantum, or
that those components carry none." As restated: how the requirement is met at first order is decided by adoption,
not by derivation: the two components carry a canonical pair of their own (Premise (TT)), on the grounds and within
the limits of the Decision above. A derivation of the premise, or a proof that the other way named fails, and
everything beyond first order stay open (open problem op.gravitational-field-at-null-momentum).

The stored results behind the requirement and the decision, each with its own label. Proved: at null momentum the
first-order field has exactly two directions that the source does not fix, the transverse trace-free ones, and four
of its ten equations are constraints
(`synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints`). Proved,
in an exact two-dimensional lattice Maxwell model with a Gauss constraint (an electromagnetic model; the step to
gravity was by analogy until the lattice model of the first-order field below): a field with no variable of its own
fails to commute with matter at a distance, the static Coulomb choice on 76 of 82 links with every matter element
that does not commute with the charge, and the retarded slaved field obeying the field equation with the source's
later detection at 878 of 2750 events spacelike to that detection, all in the forward cone of the source event; the
constraint and the Coulomb dressing do not restore commutation, and in that model canonical transverse variables
with a string dressing do, which is a statement about that electromagnetic model
(`synthesis.two-dimensional-lattice-maxwell-coulomb-slaved-field-fails-and-string-dressed-detection-commutes`).
Proved in the stored lattice model under that result's hypothesis (D), that a classical device couples to the slaved
field by the model's own coupling: the failure is a signal of first order in the device's strength, in a unitary
model; argued from it: its gravitational size outside the light cone is at most about $1.3 \times 10^{-13}$ in the
proposed experiments, and of order one for a source near 190 kg at a metre against a superposed mass of $10^{-14}$
kg; and a survey finds no stored premise that implies commutation or bounds the failure
(`synthesis.with-a-coupled-device-the-slaved-field-failure-is-a-first-order-signal-and-a-survey-finds-no-stored-bound`).
Proved, with the counts computed, in an exact periodic lattice model of the stored first-order gravitational field
with its four constraints (the symmetry of the cube, the lattice's own cone of one site a step, twice the wave
speed, matter at rest; first order only): with no variable of its own the static slaved field, the Newtonian one,
fails to commute on 3858 of 4317 curvature components and the retarded one at 8736 of the 9310 events outside the
detection's lattice cone and inside the source's (3490 of them inside the source's cone of unit speed, 3423 of these
also outside the detection's); with the field's own canonical variables the detection of a pair of masses in two
arrangements about one centre, dressed on the string between them, commutes at all 202171 events outside the lattice
cone and a coupled device has no effect there at any order, as in any local canonical lattice model once a dressing
of compact support exists; and one mass on two sites has no dressing by one Weyl operator of compact support or of
confined curvature
(`synthesis.lattice-model-of-first-order-gravity-slaved-field-dressed-pair-and-the-dipole-obstruction`). Proved: on
one null generator, with channel weights $\pm\tfrac12$, no fermion pair mode has helicity two, and for a coupling at
a point with no constraint a medium whose own elements commute with the unit $J$ of that model and with one another
outside the cone commutes exactly with the detection at spacelike events; argued from these: the lowest four-fermion
modes of helicity two on a generator are not a free part of the kind (TT) posits, and without a constraint
commutation alone does not force a canonical pair
(`synthesis.helicity-two-composites-of-light-ray-fermions-on-a-generator-and-off-the-null-plane`).

## Working with the store

- Start broad: `list_subjects`, `list_tags`, then `trail(subject)` for the
  guided walk, or `digest(subject)` for the whole subject in dependency order.
- Find: `search_claims(query)` (words, related wording, and a small preference
  for results much built upon; notes are excluded unless `include_notes`).
- List and rank across the whole store: `list_entities` (filters by subject,
  tag, status, kind, paper or proof hygiene; sorted, for example, by
  `future_cone_size` to find what is most built upon), and `get_claims` for
  many summaries at once. `list_papers` names the papers.
- Read: `get_claim(id)` (statement, levels, proofs, derived fields, the notes
  on it); `get_proof(id)` (the proof in steps, with the premises each step
  cites).
- Reason about dependence: `cone(id, "past")` (everything it rests on),
  `cone(id, "future")` (everything resting on it), `neighbourhood(id)`.
- Status words to trust: the derived `effective_status` and `holds_given`, not
  the declared status alone.
- Open problems: `list_open_problems` (filter by area, kind, difficulty, status or an
  entity) and `get_open_problem` give the curated problems to attack
  (store/open_problems.yaml): statement, why it matters, what is known, routes of
  attack, what would settle it, the entities to start from. Record the problem's id
  under `extraction.open_problem` in a draft that works on one.
- Contribute: write each new result as a folder (`entity.md`, a proof, a
  `check.py` in exact arithmetic that imports GA and reaches premises through
  `premise()`), and check it with `validate_draft` until it is clean.
  `validate_draft` runs layers 1 to 3 (and 5 on request); it never runs
  `check.py`, so put the folder under `store/` in your copy and run
  `python -m tp check-one <id> --store store` (every result's `check_command`
  in `get_claim` is the same command). The way in is a pull request adding
  the folders under `store/`, where CI runs all six layers. A hosted
  read-only server offers the reading tools only; contributing needs a clone.
  Write `ai_involved` as `'yes'`, `'no'` or `'unknown'` in quotes. CONTRIBUTING.md
  in the repository has the full rules, and docs/example-contribution/ a worked
  example.
