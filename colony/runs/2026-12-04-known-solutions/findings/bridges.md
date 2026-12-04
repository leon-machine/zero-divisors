# Bridges, run 2026-12-04-known-solutions (bridge-hunter)

Read: colony/BRIEF.md, RUN.md, all ten attack-*.md (WA, WB, JB, CB, KB final; HA, HB, JA, KA, CA drafts at the
time of reading), and the entity.md of all 18 new folders under store/claims (7 imports, 11 derived). No check.py
read. Tests are direct lookups only (statements, pins, `cone` past cones, references.yaml keys); nothing derived
at length. Labels: CONFIRMED = holds on lookup; ARGUED = holds on lookup plus a few lines of reasoning; LEAD = not
tested to a conclusion.

## Links to relay

L1. synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge (HA) <->
    synthesis.area-law-repointed-to-the-noether-charge-entropy (WB). Attackers: WB, HA (and HB, see L2).
    WB's note checked against the store. WB (ii)(c) says Wald's Fact does not supply the temperature, so (P), (R)
    stay in every repointed cone. Lookup: (P) and (R) are now proved. But the cone of
    synthesis.quarter-from-temperature@3 holds two postulates beyond the four foundation ones: (H_E)
    (synthesis.premise-boundary-state-regular-at-the-edge) and the window-reading premise. The cone of HA's
    eternal-hole entity holds only the four foundation postulates. HA (v) gives the boundary-mode state KMS at
    beta = 8 pi M, so T = kappa/2pi, for every state with (Had-K) and (Stat). With WB (ii)(a)
    (dM = (kappa/2pi) dS_W), the Clausius entropy is S_W + c. So the differential uses of the area law can rest on
    (W) + (Had-K) + (Stat), with (H_E) and the window premise out of the cone. CONFIRMED for the cones, ARGUED for
    the assembly. Three corrections to WB's wording:
    (a) The input is HA's entity, not synthesis.imported-kay-wald-uniqueness-and-no-go. That Fact is for the
        linear scalar field, and the store's boundary modes are Dirac.
    (b) "No premise" is wrong. The state hypotheses (Had-K) and (Stat) replace (H_E), and HA's decision 3
        recommends not adopting them as premises.
    (c) Value uses still need (Z) and alpha = 0, and entropy-matching uses still need (EM), as WB already says.
    The scope is the eternal Schwarzschild family. Existence of a Dirac state with (Had-K) and (Stat) is open
    (HA's KV), so the eternal route may be vacuous. For the collapse version see L2.

L2. synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit (HA) <->
    synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field (HB) <->
    synthesis.hadamard-deposit-premise (HD). Attackers: HA, HB, WB.
    - HB (v) concludes (H_E) for the smooth null-dust collapse hole "given (G) alone". HA's entity 1 proves (G).
    - HA (vi) assembles the collapse case "for finitely many channels, given (Had), (S), (A)". HB (iii) removes the
      channel restriction, and HB (v) discharges (S) and (A) for a named smooth field.
    - The imported Gerard-Stoskopf Fact, applied on HB's globally hyperbolic region O, makes (Had) satisfiable.
    Combined: on the smooth Vaidya collapse family, (H_E) in the scaling-limit reading, for all channels, holds
    for every gauge-invariant quasi-free Hadamard state on O. The only remaining input is (Had), which (HD)
    supplies through the propagation Fact. CONFIRMED by reading the three statements. Both derived entities have
    only the four foundation postulates in their past cone (checked with `cone`).
    For W: along the smooth-Vaidya family the temperature of L1 then needs neither (Stat) nor an eternal
    idealisation, only (Had) (or (HD)). That is the strongest form of WB's link (ARGUED). One caveat: whether the
    T of quarter-from-temperature is exactly the KMS parameter of the scaling-limit state of HB (iii) must be
    checked when that entity is restated.
    HB must drop (G) once HA's entity 1 is accepted (HB's own decision 2). HA's "finitely many channels" in (vi)
    is superseded by HB (iii).

L3. synthesis.hadamard-deposit-premise (HD) <->
    synthesis.scale-slot-of-null-tractor-transport-and-the-semiclassical-rnds-cauchy-horizon (CB). Attackers: CB,
    HA, HB.
    CB's note tested. (HD)'s own one-liner already stops "up to any Cauchy horizon", and its text already records
    the Hollands-Wald-Zahn divergence of the Hadamard scalar stress there. So no stored statement continues the
    deposit chain across the horizon, and there is no contradiction in the store. What CB (iv) adds is the
    transport side: under (SC), for every Hadamard scalar state (which (HD) supplies for every deposited state)
    with C != 0, the scale slot is in the Tipler-strong case (c). The deposit chain and tractor transport therefore
    stop at the same place for the same reason. The stored transport statement that does continue is the
    beta > 1/2 uniqueness branch of synthesis.charged-vaidya-cauchy-horizon-tractor-threshold@2 with Lambda > 0,
    and that branch is classical only. CONFIRMED, with three scope limits: the HWZ Fact is for a scalar field
    (the H cluster's entities are Dirac); C is "generically" nonzero, not always; and (SC) is a named hypothesis.
    Suggested wording: "stop together", not "cannot both continue". Do not pin (HD) in CB's entity, because it
    would bring a postulate into the cone; a Remark is enough.

L4. synthesis.current-boson-identification-and-partial-wave-lift-on-a-horizon (JA) <-> JB's A1 (charge lattice;
    no stored id; JB's filed entity is synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two).
    Attackers: JA, JB.
    No contradiction. JA (vi) already says the isomorphism is "on the neutral sector only", and that rotated
    fermion channels contain flip bilinears. JB's A1 is the sharper reason: a vertex operator exp(q phi_alpha) of
    a channel boson lies in the fermion algebra iff q O_alpha is in Z^N. One test against JA's only exact
    instance, the octahedron with l <= 1 (JA (iv)):
    - The rows are c_{1m,g} = (4pi/6)^{1/2} (3/4pi)^{1/2} x_i(g) = +-1/sqrt2 on the antipodal pair and 0
      elsewhere, so the least charge is q = sqrt2. Its charge vector is e_{+i} - e_{-i}, which is a flip bilinear
      between antipodal generators, of conformal weight 1.
    - The s-wave row (1,...,1)/sqrt6 needs q = sqrt6: the product of all six fermions, weight 3.
    So the charged sectors exist in JA's exact case and are exactly JA's flip bilinears. JB's "no charged sector at
    all" applies only to irrational transforms, which JA's (iv) excludes by requiring exact quadrature. Relay:
    JA can state the lattice criterion as a clause of (vi). JB's A1 should be scoped to non-quadrature
    transforms. ARGUED (three lines of arithmetic).

L5. JA's imports synthesis.imported-spherical-harmonic-decomposition-of-the-sphere and
    synthesis.imported-hodge-decomposition-theorem <-> JB's (C1) (tensor-harmonic completeness, left cited from
    memory in synthesis.regge-wheeler-gauge-...) and the channel theorem
    synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional (its (C1) = scalar plus
    spinor harmonic completeness, (C2) = the exact/co-exact split). Attackers: JA, JB, HB.
    (a) The channel theorem's (C2) and the scalar half of its (C1) are what JA's two imports state (CONFIRMED by
        reading both). Only the spinor half remains, which JA calls (SH) and HB calls "(C1) of the channel
        theorem". These are the same hypothesis under two names: use one.
    (b) HB (i) proves that the sphere operator T~ is symmetric, so eigenfields of distinct eigenvalues are
        orthogonal. That is the orthogonality half of (SH). Completeness is still missing.
    (c) For JB, a symmetric 2-tensor on S^2 splits into trace, grad-grad of scalars, the symmetrised gradient of
        co-exact 1-forms, and a transverse trace-free part. With JA's imports, JB's (C1) reduces to one fact: S^2
        has no nonzero transverse trace-free symmetric 2-tensor (no holomorphic quadratic differentials on the
        sphere; cited from memory, LEAD). JB may pin JA's imports rather than import (C1) whole.

L6. synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills (KA, Hurth 1995)
    <-> KB's findings (non-abelian defect; Hollands import is pure Yang-Mills; decision 5). Attackers: KA, KB.
    KB's decision 5 asks whether to import a matter-coupled existence result. KA's Fact covers Yang-Mills with
    Dirac fermions (flat, Feynman gauge, formal series, switching function g, adiabatic limit not taken). That
    partly answers it.
    - What it covers: the defect KB computed, (p.b)(p.c) - (q.b)(q.c) beyond the abelian telescoping, is what
      Hurth's operator gauge invariance [Q, T_n] = sum of divergences handles with the ghost terms. So the (Cov)
      clause for the store's non-abelian one-loop results can be pinned to this Fact for the gauge and fermion
      parts.
    - What it does not cover: scalar matter (the two doublets, the quartic running, the scalar parts of the slot
      module), curved backgrounds, and chiral couplings. The Fact says "Dirac fermions" and does not state chiral
      couplings, so KB's anomaly link stays open.
    KB's op.qft-non-abelian-gauge-fields text ("existence of the interacting charge is not imported") must be
    amended to cite this Fact. CONFIRMED on the Fact's text (scope paragraph and "Not in scope").

L7. KB's A1-A5 against KA (synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density;
    KA's gauge-change work in work/KA/gauge; KA's Hurth import). Attackers: KA, KB.
    - A5 resolved: KA (ii) holds "for every xi" on shell, and (iii) checks xi = 3 and 1/2. Withdraw A5.
    - A4 met by the import's own wording ("up to divergence terms", "adiabatic limit not taken", formal series).
      The record text must keep that wording. Hurth's object (S(g) on the free Fock space) is closer to (K4)'s
      phrasing than the local-algebra clause (iv) of the extension Fact, so KA's and KB's readings are compatible:
      the residue is the adiabatic limit.
    - A1, A2, A3 apply to KA's task 1 (gauge change of the photon line). It is NOT filed, so they stand as
      conditions on any filing: name an IR photon mass for the on-shell dressing; state that closed-loop shifts
      need a shift-invariant scheme; keep the scope abelian.
    - KB's subtraction entity (iii) (zero-momentum terms t^-2 at l -> 0, no IR problem) is consistent with A1: it
      is an off-shell subtraction.

L8. Cluster H <-> cluster J: HA (v), HB (iii) <-> JA (ii), (viii). Attackers: JA, HA, HB. ARGUED.
    HA (v) (eternal, given (Had-K) and (Stat)) and HB (iii) (collapse, scaling limit, all channels) both give the
    late-time boundary-mode state as the null vacuum on each generator or channel. JA (ii) proves that the null
    vacuum restricted to the currents is quasi-free, boost weight 1, KMS at 2pi/kappa on u > 0. JA (viii) (given
    (SH)) proves the null vacuum is the product over spinor-harmonic channels. So the state that J3's s-wave
    reduction attaches to the current boson is the physical late-time state under the H hypotheses: J3's state
    clause no longer needs a separate assumption beyond (Had) (collapse) or (Had-K) + (Stat) (eternal). Relay to
    JA for its Reading, and to the maintainer for the J3 v5 wording.

L9. Cluster W <-> cluster K: WB's argued Reading <-> KB's K1 per dependant. Attackers: WB, KB. ARGUED (a caution).
    WB's one-loop/induced-gravity Reading uses the stored Sakharov weights N_0 + N_{1/2} - 4 N_1. KB lists the
    gauge-field coefficient (the Krein quartet in the induced coefficient) among the (KF) users where K1 fires: a
    zero-point sum that depends on a regulator treating the quartet alike, not covered by the Ward identity.
    WB's Reading should say that its gauge-field species term carries (KF)'s regulator clause. It is a Reading
    only, so no entity changes.

L10. synthesis.h-e-on-the-eternal-hole-... (HA) <-> synthesis.imported-kay-wald-uniqueness-and-no-go (a).
     Attacker: HA. CONFIRMED, a correction.
     HA's "What is not obtained (1)" says scalar existence (Sanders 2015) is "not stored". The stored Kay-Wald
     Fact (a) already states that on the Kruskal extension such a scalar state exists, and with Kay 1993 that it
     is unique. HA should cite the stored Fact for the scalar case. Separately, the Gerard-Stoskopf Fact on the
     Kruskal field, which is globally hyperbolic (HA (i), Hawking-Ellis from memory), makes (Had-K) alone
     non-vacuous for the Dirac field. Only (Stat) is open.

## Rejected or not pursued
- R1. Kay-Wald Fact as the temperature source for the area law (WB's wording): rejected in favour of HA's entity
  (L1(a)). The Fact is scalar-only, and on Schwarzschild-de Sitter it is a no-go.
- R2. Asymptotic quasinormal modes (Motl 2002) as the standard reading of kappa(k + 1/2) (WB): no stored QNM entity
  (grep "quasinormal": none), and the literature is from memory. Not testable by lookup; it stays a lead in WB's
  file.
- R3. Kerr inner-horizon quantum fluxes as the Kerr analogue of CB (iv) (CB): from memory, nothing stored.
- R4. JB's A1 in its strong form ("no charged sector inside the fermion algebra") against JA's exact instance: does
  not apply there (L4). It is kept for irrational transforms.
- R5. Chirality of Hurth's fermions as the gate for KB's anomaly link: cannot be decided from the Fact's text. Left
  as KB's argued link.
- R6. LEAD, untested: HA's one-chart Kruskal construction (exponential radial label rho = rho_0 e^{X/rho_0}) for
  the exact Reissner-Nordstrom inner bifurcation sphere. It could remove some "beyond one flat chart" flags in
  cluster C. Those flags (on the Dafermos and Luk-Oh imports) concern the perturbed maximal development, where a
  continuous metric is all that exists, so this was not pursued.
- R7. LEAD, untested: HB's smooth null-dust field h(a) = a + (m/r)(a.l)l realises the e = 0, Lambda = 0 member of
  the stored charged Vaidya family (same derived metric f dv^2 - 2 dv dr - r^2 dOmega^2, CONFIRMED by lookup). With
  m/r replaced by (2mr - e^2)/(2r^2) it would give a flat-chart field for CB's and CA's charged Vaidya analysis.
  Global hyperbolicity would then end at the Cauchy horizon.

## Collisions (two proposals touching one stored entity or record)
- K1. synthesis.premise-boundary-state-regular-at-the-edge (H_E) v3 and op.r-premises-external: HA restates scopes
  (1) and (2) and gives record text; HB proposes recording the collapse case as met for every channel. HA says
  "finitely many channels", HB says all. Merge into one v3: scope (2) drops (G) and covers all channels (HB (iii));
  (S) and (A) are met for the smooth Vaidya field (HB (v)).
- K2. synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets@1 (and
  synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole@1): HA decision 1 (v2 without (G))
  and HB decision 4 (repoint its "not claimed (2)" to HB (ii)) both create a v2 of the same entity. Do one v2.
  HB's entity pins @1 and lists (G): re-pin after acceptance.
- K3. interior.imported-mass-inflation-stability: CB decision 4 (restate (ii') provenance, add Cameron-Sbierski
  arXiv:2609.05167, scope to strongly spherically symmetric extensions) and CA decision 2 (fold the Dafermos and
  Luk-Oh Facts into it as new clauses). The same reference key, LukOh2019a, is already cited by this Fact. CB
  decision 5 (import Luk-Oh Thms 5.1, 5.5) is already done by CA's import (Thms 5.1, 5.4, 5.5): drop it.
- K4. op.cauchy-horizon-transport record: CB's append text and CA's (pending). They are compatible (both say the
  tractor threshold sits above the L^1-Christoffel class). Merge, with CB's correction of the "L^1 threshold matches
  the optimal extendibility class" sentence. Also for the referee: CA (vii) derives Hawking-mass blow-up on rays
  near i+ by combining Dafermos (b) with Luk-Oh (b). Luk-Oh's Remark 1.10 says they do not prove that, so check that
  both theorems' hypotheses hold on the same rays in the same gauge (CB's A2: true only where d_u r stays below a
  negative constant).
- K5. singularity.q-joint-quasi-freeness-s-wave v4, the weight clause: WA decision 2 rewords it as a definition
  (possibly moving it to obj.*); WB's attack item 2 calls it "an identification of the counted array, a premise and
  not a consequence". This is a direct disagreement on one stored entity: Leon decides. I recommend WB's wording and
  no move to obj.*, because the clause still selects which modes are counted.
- K6. op.residue-killing-weights record: WA and WB both give append text. They are consistent, and WA's cites WB's
  entity. Merge into one paragraph.
- K7. synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields (KF) v5: KB removes (K3) and keeps
  (Cov); KA's Hurth import bears on the interacting part of (K4); KA's unfiled gauge change would bear on (Cov),
  abelian case. Make one v5 carrying all three.
- K8. op.qft-non-abelian-gauge-fields record: KB's text says the interacting charge with matter is not imported; KA
  imported Hurth (YM + Dirac fermions). Amend KB's text (L6).
- K9. Orphaned result: the gauge change of the photon line (Fable 5.2 draft, KA's corrected copy
  work/KA/gauge/check.py, 6/6 passing per KA). KB moved it out of store/ and does not file it; KA says it will not
  file it either. Nobody files it. The orchestrator should assign it to KA, credit Claude Fable 5.2 and Claude Opus
  5.5, with KB's A1-A3 as conditions, or drop it explicitly.
- K10. hawking.joint-j3-s-wave-reduction J3 v5: JB proposes dropping the spin-2 channel-reduction clause and
  rewording the current-boson clause to a neutral-sector isomorphism; JA's entity (vi) is that isomorphism. These
  are compatible: one v5. Also synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional:
  JA's imports discharge its (C2) and the scalar half of (C1) (L5). JB's dated note on the linearised-gravity
  channel theorem is a separate entity: no collision.
- K11. Hypothesis names: the spinor-harmonic completeness is "(SH)" in JA, "(C1) of the channel theorem" in HB, and
  JB's "(C1)" is a different fact (tensor harmonics). Use one name per fact at acceptance.
- No collision found between KA and KB filed entities, between WA and WB filed entities, or between CA and CB
  filed entities: their proved clauses differ.

## Duplicate and overlapping imports
New imports: 7, each attacker at most 3. CA: Dafermos 2005, Luk-Oh 2019. HB: Gerard-Stoskopf, Haefner. JA: Axler-
Bourdon-Ramey, Warner. KA: Hurth 1995. No source was imported twice by two attackers. Overlaps with stored Facts:
- Luk-Oh (CA) vs interior.imported-mass-inflation-stability (ii'): same paper, same reference key. The new Fact
  states the ray-wise conclusions, the old one a qualitative clause. Fold, or cross-reference (K3).
- Dafermos 2005 (CA) vs interior.imported-mass-inflation-stability: overlap only in "C^0 extension" and "mass
  inflation". The ray-wise content ((b) the limit of d_u r, (c) bounded variation) is new.
- Axler-Bourdon-Ramey and Warner (JA) vs synthesis.imported-ikeda-taniguchi-spectra-of-the-hodge-laplacian-on-spheres:
  that Fact already states, on S^n, the harmonic-polynomial eigenspaces of functions and the exact/co-exact split
  of every nonzero 1-form eigenspace. It does not state L^2 completeness or the Hodge orthogonal sum with a
  harmonic part. JA neither cites nor pins it. Partial overlap: JA should cite it, or the maintainer merges.
- Hurth (KA) vs synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products
  (iii)-(v) and synthesis.imported-brst-kugo-ojima-strocchi-and-gribov: same question, different scope (flat
  non-abelian with fermions; S(g) on the Fock space; perturbative physical unitarity). Not a duplicate; it could
  become clause (vi) of the extension Fact.
- Gerard-Stoskopf (HB) vs synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard (c)
  (existence on Robertson-Walker only) and Kay-Wald (a) (scalar, Kruskal): not a duplicate.
- Haefner 2009 (HB) vs synthesis.imported-haefner-nicolas-dirac-characteristic-problem-on-light-cones-near-the-vertex:
  different paper, not a duplicate.
- References: Hurth1995, Dafermos2005, AxlerBourdonRamey2001, Warner1983, MartelPoisson2005 and Zimmermann1969 were
  appended. LukOh2019a, GerardStoskopf2022 and Haefner2009 already existed and were reused (correct).

## Synthesis: per open record, the smallest maintainer change the filed results support
- op.r-premises-external. (H_E) stays a postulate; restate to v3 (K1):
  - scope (1), eternal hole: (H0) is a theorem (HA (iii)); (H2) and (H3) hold for every state with (Had-K) and
    (Stat) (HA (v)); drop "the whole generator lies beyond one flat chart".
  - scope (2), collapse: drop (G) (HA entity 1); all channels (HB (iii)); (S) and (A) are met for the smooth Vaidya
    field (HB (v)); the residue is (Had) alone, which (HD) supplies.
  - One v2 each of the two stored collapse theorems without (G) (K2).
  - Record text: merge HA's and HB's.
- op.null-positivity-curved-horizons. Append to "known": for every state with (Had-K) and (Stat) the generators'
  state on the Kruskal horizon is the null vacuum, so null translations are positive (HA (v)). What is open is
  unchanged in kind: the two state hypotheses are standard, not derived from a principle of the series, and
  existence of such a Dirac state is open (scalar: Kay-Wald Fact (a)).
- op.residue-killing-weights. No theorem. Append the merged WA and WB text (K6). Reword (Q)'s weight clause per K5
  (Leon decides). Optionally repoint the differential uses of synthesis.quarter-from-temperature to (W) plus the
  temperature from L1 or L2.
- op.counted-mode-energy. Append WB's text: the label function is S_W read backwards given (EM); what is open is
  (EM).
- op.helicity-per-boundary-mode. J3 v5 (K10): drop the spin-2 channel-reduction clause (JB's entity, given (C1));
  replace the current-boson clause by the neutral-sector isomorphism of JA (vi), with JB's A1 lattice criterion
  (L4) and A2 (no covariance about the ray for s != 0) stated. Partial-wave lift: proved for the scalar (JA (v)),
  for Maxwell given (M) (JA (vii)), and for Dirac given (SH) (JA (viii)). Restate the channel theorem to pin JA's
  imports for (C2) and the scalar half of (C1) (L5).
- op.qft-loops-and-renormalisation. one-loop QED v6 per KB, citing KB's entity as a note rather than a pin (cycle
  risk). Retire (K3) from (KF) (Leon). Merge the record texts.
- op.qft-non-abelian-gauge-fields. Restate synthesis.ghost-quanta-are-unnecessary-...-at-second-order (iv) to v2,
  pinning KA's tree entity, so (T) is discharged. (KF) v5 (K7). Record: the interacting part of (K4) is reached by
  Hurth for YM + Dirac fermions as formal series up to divergences. The residue is the adiabatic limit, scalar
  matter and chirality (anomaly cancellation stored per generation), and curved backgrounds beyond Hollands'
  cohomology. Decide K9.
- op.cauchy-horizon-transport. Append the merged CA and CB text (K4), with the L^1 correction. Restate
  interior.filtration-cauchy-horizon-read-literature clause 2 per CB decision 3. Change interior.imported-mass-
  inflation-stability per K3. Add a Remark citing L3 (HD and HWZ stop together at the RNdS Cauchy horizon, under
  (SC)).
- op.kerr-ring, op.generic-weighted-limit. Nothing filed (CA still drafting). CB's one-sentence correction of the
  Dafermos-Luk wording in op.kerr-ring "known".

Imports needing Leon's acceptance (7):
1. synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields (HB)
2. synthesis.imported-haefner-hawking-effect-for-dirac-fields-in-a-collapse-to-kerr-newman (HB)
3. synthesis.imported-spherical-harmonic-decomposition-of-the-sphere (JA)
4. synthesis.imported-hodge-decomposition-theorem (JA; partial overlap with Ikeda-Taniguchi)
5. synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills (KA; page range
   from memory per its note)
6. synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry (CA)
7. synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon (CA; same source as
   interior.imported-mass-inflation-stability (ii'), fold or keep: K3)
Not imported, cited from memory, that would be needed next: tensor-harmonic completeness or the absence of TT
tensors on S^2 (JB); spinor-harmonic completeness (SH); a stationary Hadamard Dirac state on Kruskal (HA's KV);
Cameron-Sbierski arXiv:2609.05167 (read by CB, proposed only as provenance); Gibbons-Hawking 1977 (section not
confirmed).
