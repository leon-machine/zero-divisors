# Attacker EB (adversarial, cross-pollinating): op.einstein-from-the-field-theory

Status of this file: routes, choice and kill conditions were written BEFORE any computation (section 1 to 3).
Results are appended below them and labelled proved / computed / argued / conjectured.

## 1. Orientation (direct lookups, no computation)

What the store holds (read in full: the two results of 26 November, the three of 27 November, Premise (TT), the
Weyl-flat result, the first-order result at null momentum, conventions section "Gravity and the graviton"):

- R2 (field equation linear in the curvature with a conserved source): given (Q) affine in the curvature operator
  and of nothing else, and (C) the matter's stress map, conserved, as the whole source, the equation is
  G(a) + Lambda a = -8 pi G T(a). No model shows that (Q) or (C) cannot be dropped. Its note says "(Q) is exactly
  what Lovelock's theorem would remove" (Lovelock removes linearity, not the bound on the order).
- Second-order stress, clause (viii): under (M1) first-order coupling to T and (M2) matter conserved in the field,
  the second-order source must have the flat divergence of t; "the condition fixes the flat divergence of that
  source and nothing more"; only multiples of t were compared.
- Weyl-flat result: (iii) varying within the Weyl-flat class sees the trace only; (v) the response of matter is
  -1/2 <h, T>; (vi) one coupling at soft momentum for point sources, ASSUMING invariance under every displacement
  of the polarisation (computed on one five-momentum configuration).
- First-order result R1: (v) the operator is the Einstein map under (L), (D), (V); (vi) the constant under (N).
- Premise (TT): a canonical pair on the two transverse trace-free directions at each null momentum, first order,
  no self-coupling, "gives no derivation of the field equation".
- Corner result: (i) omega(h, Delta_xi) = 2 E[h](xi) + div Psi identically (off solutions too); (v) the first law
  about every cut, given the first-order equation. The converse is not stated.
- Stored independence results near this problem: Nordstrom on twistor-flat fields (consistency does not select
  Einstein); (Loc) one-coupling clause independent (entropy density model); (FS) independent.

Observations before choosing (argued, from the stored texts):
(O1) The polarisation of the (TT) mode is trace-free. A coupling of the mode to the trace alone is therefore not a
     second kind of coupling: it is zero. So kill condition E3, as worded, has to be decided in two halves:
     "a source that is not conserved" and "the mode does not couple at all".
(O2) Clause (vi) of the Weyl-flat result ASSUMES displacement invariance of the coupling. The Weinberg step
     proper is that a rotor fixing the null momentum moves the polarisation by a displacement, so rotor
     covariance of the coupling IMPLIES that invariance. That step is not stored. For null k and v orthogonal to
     k, (kv)^2 = 0, so the rotor is 1 + kv/2 exactly, with rational entries: it can be done in exact arithmetic.
(O3) Covariance can only constrain a coupling that exists. Nothing in (TT) says matter emits the mode. What the
     store does hold is that matter RESPONDS to hb (response -1/2 <h, T>). For a canonical pair, an element of the
     joint algebra that depends on a* fails to commute with a: whatever reads the pair writes it. That is a third
     input (one generator for the joint evolution), not Lorentz covariance.
(O4) The soft limit sees total momentum only. Identically conserved terms (improvement terms, quadratic-curvature
     self-sources with two extra derivatives) are invisible at leading soft order. So covariance of the mode's
     coupling cannot reach (Q).

## 2. Routes considered

Route 1 (the problem's own, RUN.md EB.1): Weinberg's argument in the store's terms, at soft momentum.
  Delivers: the null rotations act on the two free directions by displacements (so the mode is the class, which
  is how the stored first-order result defines it); a coupling of the class to a source is covariant only if the
  source is conserved up to a multiple of the identity; at soft momentum one coupling for all matter.
  Needs: that the mode couples; the pole structure of emission from external lines (matter with momenta).
  Fails if: the null rotation does not act by a displacement in the store's convention (KB1), or covariance is
  met by a non-conserved source.
  Expected limit (O1, O3, O4): it gives "universal or zero", only at soft momentum, and nothing on (Q).

Route 2 (from another subject: horizons and the corner charge, RUN.md EB.3): the converse of the first law.
  Delivers: if the area first law holds about every cut of every null plane with the matter's boost energy, the
  null-null components of E[h] + 8 pi G T vanish for every null direction, and with conservation the first-order
  equation follows, the trace-free channel included.
  Needs: the off-solution form of the corner identity (stored, clause (iv)), and the area side as a hypothesis.
  Fails as a derivation of (C) "from the imported first law alone": the imported Fact is about the matter's
  entropy and boost energy; that the entropy difference is the area combination over 4G is hypothesis (S) of the
  corner result or (Loc). Expected outcome: an equivalence at first order (area first law for all cuts <=> the
  null-null first-order equation), which is the stored Clausius route at first order, not a new premise count.
  Test: is the equivalence exact from the stored identity, and does a trace-only field violate the area law.

Route 3 (own): a ledger of hypotheses with an exact independence model for each.
  For each of (i) trace-only coupling, (ii) unequal couplings, (iii) an equation not affine in the curvature,
  (iv) an extra massive mode: build the model exactly (symbols at a momentum, or second order on the flat
  field), list every stored condition it satisfies, and name the one it violates.
  Delivers: the shortest list under which R2's conclusion holds, with a model showing each item cannot be
  dropped; or the gap.
  Needs: for (ii) a statement of what "one generator" (action equals reaction) means in the store's terms; for
  (iii) an identically conserved quadratic self-source that is invariant under first-order gauge changes.
  Fails if: a model violates a stored premise I have missed (then that premise is the derivation the problem
  wants, a better result than the model).

Route 4 (own, considered and not chosen as the main line): attack on (TT) + no-signalling as a selector beyond
  first order: causality constraints on cubic curvature terms (Camanho, Edelstein, Maldacena, Zhiboedov 2014,
  from memory, not read). Would need the field beyond second order and eikonal resummation; no stored object
  reaches it. Recorded as a lead in "Unexpected links" only.

## 3. Choice and kill conditions (registered before computing)

Choice: Route 3 as the frame, with Route 1 executed as its clause on what covariance of the mode's coupling
forces, and Route 2 tested by one identity. Reason: R2 already gives sufficiency of (Q) and (C); the missing
half of the open problem's record is necessity (what cannot be derived) and how far (TT) moves (C). An
independence model is checkable in exact arithmetic; a claimed derivation of (C) from (TT) is, by (O1) to (O4),
expected to fail, and the candid result is where it fails.

Run kill conditions that are mine: E3, E4 (RUN.md). My own, added here:
- KB1. The rotor 1 + kv/2 does not carry each transverse trace-free map to itself plus a displacement at k.
  (Then the Weinberg step is false in the store's convention and Route 1 ends.)
- KB2 (decides E3). A source J with J(k) not a multiple of k pairs covariantly with the class of the mode
  (E3 fires in its first half), or: the zero coupling is the only thing covariance excludes nothing about
  (E3 fires in the form "covariance grants a decoupled mode"; expected by O1/O3). Either firing is recorded.
- KB3 (decides E4). There is a second-order equation E[h2] = -8 pi G (T2 + t) - c Theta, Theta quadratic in the
  first-order curvature, symmetric, covariant, identically conserved, invariant under first-order displacements
  and rotation gauge changes, not zero on first-order solutions, which meets (M1), (M2), (L), (D), (V), (N) and
  (TT). Then E4 fires: on the scope "stored premises without (Q)", Einstein's equation does not follow at
  second order.
- KB4 (against my own model iii). Theta is the first-order Einstein map of a local quadratic field q
  (a reparametrisation in the sense of clause (iv) of the second-order result) on first-order solutions: then
  the model is Einstein's equation for a redefined field and its weight as a counter-model is less; it must be
  reported as such. Test at the level of symbols for two crossing waves; if not decidable in the time, say so.
- KB5 (against model ii). Two species with couplings 1 and c: if the flat divergence of the second-order source
  fails to close for c not in {0, 1} even when each species responds to hb itself, then unequal couplings are
  excluded by (M2) alone and model (ii) is withdrawn. Expected instead: closes for every c when each species is
  conserved in the field (Bianchi), and fails as (c - c^2) F only under one generator.
- KB6 (against model iv). The extra-mode operator changes the kernel at null momentum (more or fewer than two
  free directions): then (TT)'s antecedent excludes it and the model is withdrawn.
- KB7 (Route 2). A Weyl-flat (trace-only) first-order field satisfies the area first law about every cut for
  generic matter: then the first law does not reach the trace-free channel and the lead ends.

What would count as overclaiming, to be avoided: calling the cone result "the whole-stress clause" (it is the
clause at null momentum under a named third hypothesis); calling a second-order model a model of the full theory.

## 4. Results (after computing). Labels: proved / computed / argued / conjectured

Filed: `synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models`
(store/claims/, version 1, status proved, open problem op.einstein-from-the-field-theory). One entity; the
second slot is not used. Gates on 30 November: tp.lint 0 errors 0 warnings; tp.checkone 8 of 8 check functions
pass; tp.mutants ok on all 8 (no W413). Scratch: work/EB/ (common.py, s1_weinberg.py, s2_models.py, s4_cubic.py,
s4b_control.py, s5_dust.py, dbg.py).

### 4.1 Route 1, the Weinberg step in the store's terms
- proved (clause (i)): for null k and v.k = 0 the rotor 1 + kv/2 fixes k, acts on vectors by
  a + (v.a)k - (k.a)v - Q(v)/2 (k.a)k, and carries every symmetric h with h(k) = 0 to h + displacement of
  xi = h(v) + (v.h(v))/2 k. The two free directions are moved by displacements; their curvature is fixed; the
  xi span the vectors orthogonal to k. KB1 did not fire.
- proved (clause (ii)): <eps, J> is unchanged by those rotors iff J(k) is a multiple of k, i.e. J is conserved
  up to a multiple of the identity; the mode pairs to zero with the identity. So E3, first half, did NOT fire:
  no covariant coupling to a source that is not conserved (beyond a trace part the mode cannot see).
- proved given the pole form (P) (clause (iii)): at soft momentum, one coupling for all bodies that react with
  one another, OR none. This derives the displacement invariance that clause (vi) of the stored Weyl-flat result
  assumes. Bodies of null momentum couple (the trace-free channel is reached).
- E3, second half, FIRED in this form: covariance and (TT) alone allow the common coupling to be zero. "A
  coupling to the trace alone" is not a second kind of coupling, it is no coupling. The Weinberg route by itself
  gives "universal or nothing"; it does not give that the trace-free stress IS a source.
- proved (clause (iv)): what reads a canonical pair writes it ([a, H] = sum i z^(i-1) d^j M_ij). Given (TT), the
  stored response (R) and a new named hypothesis (U) (one generator of the stated form for the pair and the
  matter, and the reading of the first-order source on the cone as the matter element in [a, H]/g), the source
  on the cone along the two free directions is that of the whole stress, one constant. (U) is strong: it carries
  the identifications, so this step is short. It is what the stored lattice model has and what (TT) does not say.
- What the step needs beyond (TT), precisely: (R) and (U) for a nonzero coupling; (P) for the soft form.
  What it cannot reach: anything away from the cone (model A), anything about (Q) (models C, D).

### 4.2 Route 3, the independence models (each an exact model on a stated scope)
(i) trace-only / scalar admixture, model A (proved, first order): S = T + beta/3 tr T (id - pp/Q(p)); stored
   operator, covariant conserved source, exchange 8 pi G (B - beta/6 tr tr)/Q(p), static coupling times
   (1 - beta/3) (so (N) holds with G_N = G(1 - beta/3)), nothing on the two free directions at null momentum.
   Excluded only by "the matter's stress is the WHOLE source" (C) / no further field / locality. Pure
   Nordstrom (field confined to the Weyl-flat class) is already stored; under (TT) it is excluded because it
   has no free transverse trace-free direction, but the admixture family is not.
(ii) unequal couplings, model B (equation proved at every order from the stored contracted identity; exact
   two-dust model at second order computed): G = -8 pi G (T_A + c T_B) with each kind conserved in the field is
   consistent for every c (active mass different from passive mass). KB5 did not fire. Under one generator
   (the second kind responding to c h) the second-order source fails by (c - c^2) F_B: at c = 3 the defect is
   6 times the flat divergence of the second dust's stress, (0, 2321/5000, 11/200, 3663/8000) at the sample
   point. Excluded by: "whole" in (C); or one generator; or, on the cone, clause (iv).
(iii) not affine in the curvature, model D (conservation and invariance proved; the rest computed): the
   self-source Theta, a.Theta(b) = sum (e^c ^ a).(d_c d_d P)(e^d ^ b), P the square of the first-order
   curvature operator, is symmetric, identically conserved, invariant under first-order displacements and
   rotation gauge; nonzero on 15 of 15 pairs of crossing vacuum waves; NOT G_p[q] for any combination of 21
   local quadratic fields (rank 12 against 13; positive control 12 against 12). KB3 fired, so E4 FIRED on the
   scope "every stored first-order condition, (M1), (M2), (TT), second order, without (Q)": the equation is
   not Einstein's at second order. KB4 did not fire for this Theta. It DID fire for the scalar variant
   (id grad^2 - grad grad)(R_1^2) = -E[R_1^2 id], which is a reparametrisation (so I did not use it).
   The requirement of no signal outside the light cone is untouched at this order (perturbation about the flat
   field keeps the flat cone); beyond it see "Unexpected links".
(iv) extra massive mode, model C (proved, first order): G_p + mu (Q(p) id - pp) R_p; kernel at null momentum
   unchanged (6 = displacements + two free directions), extra kernel direction id at Q(p) = 1/(3 mu). KB6 did
   not fire: (TT)'s antecedent does not exclude it. Excluded by (L) (homogeneous of second order) / (Q).

### 4.3 The shortest list, as far as this run can say
Sufficient (stored, R2): the definition of the field with its torsion equation; (C) the matter's stress map,
conserved, is the whole source; (Q) affine in the curvature operator, of nothing else; (N) names G; matter
without spin. Necessary on the scopes of the models: (C)-"whole" (A first order, B all orders), (Q) (C first
order, D second order). What (TT) buys: (C) on the cone along the two free directions, given (R) and (U).
What it does not buy: (C) off the cone; (Q). A statement that NO shorter list from the stored premises works
is proved only in this sense: each model satisfies every other condition named in the store's first-order and
second-order results and in the entity. I did not audit every postulate of the store against the models (the
models never leave first/second order gravity about the flat field with classical matter, so postulates about
the tower, horizons or the descent do not bear on them: argued).
A sharper wording of (Q) suggested by the models (argued): (Q) = (Q1) no field other than the gauge field and
the matter enters [violated by A in its local form] + (Q2) no derivative of the curvature [violated by C, D]
+ linearity in the curvature, which the imported Lovelock Fact gives in four dimensions once (Q2) holds.

### 4.4 Route 2, the first-law converse (proved from stored clauses, three lines; NOT filed, no check)
Stored corner result, clause (v): d_lambda(-B.Psi) + transverse divergence = -2 lambda n.E[h](n) for EVERY h
(off solutions too). So for a first-order field h and a conserved T: the balance "boost energy crossing
N_+ about the cut lambda_0 = area combination/(8 pi G)" holds for every cut of every null plane and every
window iff the integral of (lambda - lambda_0) n.(E[h] + 8 pi G T)(n) vanishes for all of them, iff
n.(E[h] + 8 pi G T)(n) = 0 at every point for every null n (differentiate twice in lambda_0), iff
E[h] + 8 pi G T = phi id (stored Weyl-flat clause (iv)), and conservation of both sides makes phi constant.
So at first order: [area first law about every cut of every null plane] <=> [first-order equation up to a
constant multiple of the identity], the trace-free channel included. KB7 did not fire: a Weyl-flat field
h = 2 phi id has n.E[h](n) proportional to d_n^2 phi, and the law for all n forces the trace-free part of the
Hessian of phi to equal that of T, which fails unless the density is uniform (agreeing with the stored
twistor-flat result). Verdict on the lead: the converse is true and elementary, and it does give (C) for the
expected stress with T defined by the matter's boost generator alone (no variation off the Weyl-flat class is
needed to define n.T(n)); but its hypothesis is the AREA side (entropy difference = area combination / 4G for
every cut: hypothesis (S) of the corner result, or (Loc)), not the imported first law alone. It is the stored
Clausius route at first order in identity form. No premise is saved. The ending condition of the attack item
of 24 November ("it ends if defining T already needs a variation off the Weyl-flat class") is NOT met; the
item ends for a different reason, the area hypothesis.

### 4.5 Attack on EA's closure route (EA's file was still its pre-registration when read, twice)
Not a refutation of results (none were written yet); four points EA's entity should answer.
1. (CON) contains (C). EA's hypothesis (CON) puts the matter's energy and momentum densities into the four
   constraints, in the gauge of a frame. If that holds in every frame (covariance), the full equation follows
   with no bracket: a symmetric map X with X(u) = 0 for four independent u is zero, so "the 0-mu equations
   with the matter's 0-mu stress in every frame" IS "E[h] = -8 pi G T". So EA's prediction P3 (closure forces
   the coupling to the whole spatial stress) may be a consequence of (CON) plus rotor covariance alone; this
   is EA's own kill condition KA6 and should be tested exactly that way.
2. (LOC2) is where (Q) is assumed. EA's P4 already expects "fixed only up to squares of the first-order
   curvature if higher derivatives were admitted". Model D is such a family member written covariantly, and
   it is not a reparametrisation; a closure theorem under (LOC2) therefore cannot be reported as deriving (Q).
3. (CAN) is more than (TT) (EA says so). Canonical variables on all six components plus closure is the
   setting in which Hojman, Kuchar and Teitelboim obtain the equation (from memory, not read); the content of
   "the canonical variables are (h, pi) and nothing else" is the exclusion of models A and C (further
   fields). So closure trades (C)+(Q) for (CAN)+(CON)+(DS)+(LOC2); the count of premises does not drop unless
   one of those is derived.
4. Circularity asked in RUN.md: the bracket structure {C[N], C[M]} = C_i[N dM - M dN] is the algebra of
   displacements of the plane. Asking the constraints to close with THOSE structure constants presupposes the
   displacement gauge structure of the stored definition (its clause (e)) beyond first order. That is a
   property of the definition, not of the field equation, so it is not circular with respect to clause (f);
   but then closure is the canonical form of "the equation is covariant and its divergence vanishes", which
   R2 already uses. What closure can add over R2 and the stored second-order result is the constant in front
   of the field's own quadratic term without assuming (M2); model B says what to check: with two kinds of
   matter coupled with 1 and c in the constraints, closure must fail as (c - c^2) if it is to be more than
   the Bianchi identity.

## Unexpected links
- To op.derive-loc-and-r-loc: the one-coupling clause of (Loc) has, in model B, an exact companion on the
  field-equation side (active and passive mass), and clause (iv) gives one coupling on the cone from (TT),
  (R), (U). The stored Loc independence model (entropy density 1/4 (1 + cQ)) and model B are two faces of
  "one coupling is not forced by conservation".
- To the open datum xi_R (curvature coupling of the doublets): a source T + gamma (Q(p) id - pp) psi with psi
  a matter scalar is the improvement term. It is invisible on the cone and at soft momentum (clauses (ii),
  (iii), (v)), so neither (TT) nor covariance can fix xi_R; with a nonzero vacuum value of the scalar it is
  model A with psi a matter field (a Brans-Dicke-like mixing). Argued; standard.
- To N (the number N) and S (the spectrum): none found that I would defend. One remark for S: the
  second-order source of the (TT) pair on a null congruence is fixed only up to terms like Theta, which vanish
  on a single plane wave and on parallel waves (R_k[eps](k ^ b) = 0 because (k ^ b).k = (b.k) k and eps(k) = 0:
  one line, not in the check) but not on crossing ones; so SB's lead 2 (the vacuum of the pair sourcing the expansion) inherits the hypothesis (Q). Not tested.
- Causality as a selector beyond second order (from memory, not read: Camanho, Edelstein, Maldacena,
  Zhiboedov 2014): cubic curvature terms are argued there to violate causality at tree level unless further
  massive states exist. If that argument were carried out in the store's terms, the series' own Requirement
  (no signal outside the light cone) would exclude model D and could replace part of (Q). This is the one
  place where a stored requirement might shorten the list; it needs the field beyond second order.

## Proposed text for the open-problem record (op.einstein-from-the-field-theory), for the maintainer
Known, to add (30 November): "The covariant-coupling route under Premise (TT) is carried out
(\claimref{synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models}). The
rotors fixing a null momentum act on the two free directions by displacements, so a coupling of the mode is
covariant only for a source conserved up to a multiple of the identity, and at soft momentum, given the pole
form, only with one coupling for all matter, which may be zero (proved). That matter emits the mode it responds
to follows from an identity of a canonical pair under a further named hypothesis (U), one generator for the
pair and the matter; with (TT), the stored response and (U) the trace-free stress is a source on the cone,
along the two free directions, with one constant. Away from the cone and for condition (Q) the route gives
nothing: four exact models (a scalar admixture, first order; unequal couplings, every order as an equation,
second order as a model; a fourth-order term with a massive mode, first order; a conserved self-source
quadratic in the curvature that is no local reparametrisation, second order) satisfy every other stored
condition. So on those scopes neither (Q) nor the word whole of (C) follows from the rest with (TT). The
converse of the corner first law holds at first order (the area law about every cut of every null plane is
equivalent to the first-order equation up to a multiple of the identity) and saves no premise: its hypothesis
is the area side."
Attack items, to reword: the item of 24 November on the covariant coupling becomes "derive hypothesis (U) (one
generator for the first-order pair and the matter) or the absence of a further field, from the series'
structure"; add "condition (Q): a reason for no derivative of the curvature; test whether the Requirement of no
signal outside the light cone excludes a cubic curvature term beyond second order".
Success clause: unchanged. This run does not meet it: nothing is derived with fewer premises, and the
negative half is proved only on first and second order scopes with classical matter.

## Decisions for Leon
1. (U): register as a postulate beside (TT), keep local to the entity (as filed), or fold into (TT)'s wording.
   Without it (TT) gives no source at all; with it, the cone only.
2. Whether (Q) is reworded as (Q1) no further field + (Q2) no derivative of the curvature (+ Lovelock, imported).
3. Whether the open-problem record takes the text above and the reworded attack items.
4. Whether clause (vi) of the stored Weyl-flat result cites the new clauses (i) to (iii) for the invariance it
   assumes, and clause (viii) of the stored second-order result cites the new (vi) and (viii).
5. No assumes edge to (TT) is declared (maintainer-only); the application in clause (iv) names (TT), (R), (U).
6. Whether the first-law converse (4.4) is worth a clause in the corner result (it is three lines from its
   own clause (v) and the Weyl-flat clause (iv)); not filed here.
7. Literature: Weinberg 1964 and 1965 were read through their abstract pages only (summarising fetch);
   reference Weinberg1965 appended to store/references.yaml. Bondi 1957, Brans and Dicke 1961, Stelle 1978,
   Goroff and Sagnotti 1986, Feynman's lectures, Hojman-Kuchar-Teitelboim 1976, Camanho et al. 2014: from memory.

## What is weak, said plainly
- (U) does most of the work in the one positive statement. A referee may fairly call the application in
  clause (iv) close to a restatement of (U).
- The models are low-order. D is not shown to extend to a consistent equation at all orders (it is the
  second order of a cubic-curvature functional's equation: argued, standard, not derived here).
- Completeness of the 21-field list is argued by enumeration, not proved; parity-odd fields are excluded by a
  parity argument.
- The pole form (P) is taken as a hypothesis; its derivation needs an S-matrix the store does not have.
