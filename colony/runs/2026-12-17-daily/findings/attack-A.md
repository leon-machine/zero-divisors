# Attack A (constructive), run 2026-12-17-daily

Status of this file: written before any computation (plan, routes, tests), then extended as results are reached.
Order of work: I1, I3, I2. Scratch: colony/runs/2026-12-17-daily/work/A/.

## I1. Einstein's cross term on a plane-fronted field, the step to a delay, model D's coefficient

### Orientation (read at current versions)
- op.einstein-from-the-field-theory: attack item of 30 November; the `known` paragraph of 15 December ("Not done:
  the passage from that term to a delay, the term of Einstein's theory in the same normalisation, the regime in
  which an advance would be resolvable, the characteristics of model D's equations").
- synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only@1 (uses
  nothing; (DL) is a hypothesis "at first order in a plane-fronted field and to leading order in the wavelength").
- synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models@1, clause (viii):
  model D is G1[H2] + G2[H1] + l^4 Theta[h] = -8 pi G T2, Theta the second derivative of the square of the
  first-order curvature; bilinear part on two exponentials (p ^ a).(R1 R2 + R2 R1)(p ^ b).
- synthesis.second-order-stress-of-the-first-order-gravitational-field@1: G2[H1] is the eps^2 coefficient of the
  Einstein map of hb = id + eps H1; h = -(H1 + H1^T); clause (iv): displacements, rotations and the second-order
  parametrisation change G2 by G1 of a quadratic field plus terms carrying G1[H1].
- Working notes of day 2 (work/A/i2_modelD_delay.py): model D's on-shell matrix
  M_D(q) = -(1/4)(k.l)^2 [[Re z^4, Im z^4], [Im z^4, -Re z^4]] on six points.

### Routes
R1 (the problem's own, the day 2 normalisation). The symbol of the bilinear part of G2 on two formal exponentials,
   computed exactly with lib/gtg.py and the truncated ring in eps of the stored second-order check: H1 =
   H_s e^{k1.x} + H_w e^{l.x} as 2-jets at the origin, the coefficient of eps^2 of the Einstein map, its part
   bilinear in the two by polarisation. Shock component h_s = P_k at k1 = q + lambda k; wave in N_l; pair with
   N_p at p = l + k1 null. Delivers Einstein's 2 x 2 matrix in exactly the normalisation of model D's (the same
   equation, the same pairing). Needs: h = -(H1 + H1^T), so H1 = -h/2 for a symmetric choice. Fails if the matrix
   has a trace-free part (then (DL) or its use on on-shell terms is wrong).
R2 (another subject: the exact plane-fronted field, where the linear equation of a wave is closed). hb = id +
   (profile) k k is exact; linearise about it. This is B's assigned second route; I do not duplicate it, I use it
   only as the scalar control: for a scalar the derived wave operator is box - eps f chi (k.grad)^2 exactly.
R3 (own: the step to a delay as an exact identity of the wave operator, then the on-shell pairing as the
   coefficient). For harmonic F(y), X' = chi and a wave W with grad F . grad W = 0:
   box [X(u) F(y) (k.grad) W] = 2 chi(u) F(y) (k.grad)^2 W. So a cross term c chi F (k.grad)^2 W on the two free
   directions is solved at first order by the wave translated along k by (c/2) X F, a translation that does not
   depend on the wavelength. What is not exact: the divergence of that field is X n(grad F) (k.grad)W, not zero,
   so the constrained components enter at relative order (wavelength times the gradient of the delay). Delivers a
   delay map at leading order in the wavelength with a stated remainder; the on-shell pairing with the tilted
   outgoing directions m_j' is the exact statement of the same thing in momentum space.
Choice: R1 for claims (a), (c), (d); R3 for claim (b). Reason: R1 is the only route in which Einstein's theory and
model D sit in one equation with one normalisation; R3 turns "on-shell term" into "delay" by one identity that an
exact check can pin, and says plainly what is dropped.

### Tests registered before computing (how each is run)
- K1.1: the 2 x 2 matrix of Einstein's cross term on (n_+, n_x) in, (n_+', n_x') out, at six on-shell rational
  points with q in different directions: trace-free part and J_N part must vanish. Run also at parametrisations
  r = 0, 1/2, 1 of the second-order field.
- K1.2: redo with the shock leg changed by a displacement Delta_{k1}[xi] (xi generic, symmetric H1 = -h/2 and with
  an antisymmetric part added), with the wave leg changed by Delta_l[xi], and with a rotation part beta_B on each
  leg. Expected from the stored clause (iv): changes proportional to G1 of the shock leg, that is to Q(q) times
  the component (a Laplacian of the profile: zero off the source). Record exactly what changes.
- K1.3: R3's identity checked on polynomial jets; the divergence term computed; the verdict is "leading order in
  the wavelength" unless the remainder vanishes.
- K1.4: model D's trace-free coefficient after the same step, as an exact rational times l^4 D^4 f; order
  compared with what is dropped (the remainder of K1.3 is of relative order wavelength x gradient; model D's term
  is of relative order l^4/b^4 and independent of the wavelength).
- K1.5: controls that must NOT return the identity: model D (trace-free), and Einstein's term with the wave leg
  off the two free directions (a non-transverse polarisation) or off shell (lambda not at its on-shell value). A
  scalar control: the exact derived wave operator of the plane-fronted field gives the common delay. Helicity one
  and model C are B's; if the store has no coupling of the Maxwell field in a form I can run in time, I say so.
- K1.6: wording only: "Einstein's cross term computed, (DL) tested in one theory, model D's coefficient with its
  normalisation, under named hypotheses". No "excluded", no "(Q') derived".

## I3. Hypothesis (W): the rate of change of B - L by exchange of a heavy singlet

### Routes
R1 (the outside idea as posed). The effective term of second order in the Majorana element at energies below the
   heavy masses, coefficient m/v^2; the two classes of processes; cross-sections as rational multiples of
   Tr(m m~)/(pi v^4); thermal rate with classical statistics; Gamma/H = T/T_W.
R2 (store-first). Find what the store holds of the light mass map (eigenvalues only, or the map), of v, of the
   expansion law and of the cap; state T_W as an enclosure in those; compare with the cap 7.3 x 10^8 GeV.
R3 (own: a bound that needs no flavour data). Tr(m m~) = sum of the squares of the light masses, bounded above by
   (sum of the masses)^2 and below by the heaviest mass squared; so the stored mass sum floor and the heaviest
   mass enclose the rate without mixing data. The margin needed is about four orders (T_W near 10^12 to 10^13 GeV
   against a cap below 10^9 GeV), so a coefficient good to a factor of ten decides K3.1.
Choice: R3 on R2's inventory, R1's amplitude stated in the algebra only as far as the day allows. The cross-section
coefficient is the published one unless I can derive it in session; if only quoted, nothing is filed (no imports)
and the result is an account with the numbers.
### Tests registered
K3.1: T_W enclosure against 7.3 x 10^9 GeV (ten times the cap). K3.2: inventory by id and version. K3.3: classical
statistics, labelled. K3.4: the published coefficient read in session and converted. K3.5, K3.6: wording.

## I2. The storey against the free first-order curvature: the map, the ratio, the match with (AF)

### Routes
R1 (the record's): write the lowest five states of each module as polynomials in the oscillators, send them to the
   constants C_t v by the day 3 dictionary, extend by one raising element, check all fifteen generators at level 1.
R2 (other subject: the stored Maxwell modes and the reflection of e_-): find a stored antilinear or linear map
   exchanging V_{+I_4} and V_{-I_4} (the reversal of the transverse orientation, the reciprocal), and test whether
   it intertwines the conformal generators; the ratio of constants is then its Jacobian on the lowest level.
R3 (own): the map W -> W I_4-conjugate in the field variable: C_{+I_4} C_{-I_4}^{-1} restricted to constants is an
   explicit real-linear map between the two lowest levels; compute whether it commutes with the compact
   subalgebra, and read the ratio from the stored form h_0.
Choice: R2/R3 for claim (b) first (one exact computation, decides the recorded decision), R1 only if time is left.
Third in priority: likely an account, not an entity.
### Tests registered
K2.1: each candidate map against the generators (which fail to commute). K2.5: the same at weight 2 (helicity
one). K2.4: no clause may use (TT), (AF) or the storey premise. K2.6: wording.

## Results (written as reached)

(none yet)

### I1 result 1 (COMPUTED, exact; script work/A/i1_einstein_cross.py) : Einstein's cross term is a multiple of the identity
Equation of the stored model D: G1[H2] + G2[H1] + ell^4 Theta[h] = -8 pi G T2, h = -(H1 + H1^T). Formal
exponentials H1 = -(1/2) P_k e^{k1.x} - (1/2) n e^{l.x} (so h = P_k e^{k1.x} + n e^{l.x}), k = e0 + e3,
l = omega (e0 - e3), k1 = q + lambda k, lambda = -Q(q)/(2 k.l), p = l + k1 null, n in {n_+, n_x} built on e1, e2,
outgoing n' built on m_j' = m_j - (m_j.p / k.p) k. The part of G2[H1] bilinear in the two, paired with n':
    M_E = -(k.l)^2 [[1, 0], [0, 1]]      at all six points of day 2 ((omega; q) = (1;1,0), (1;0,1), (2;1,1),
                                         (1;2,1), (3;1,-2), (1;3,4)), exactly, no trace-free part, no J_N part.
Model D's term at the same points, same pairing (recomputed): M_D = -(1/4)(k.l)^2 [[Re z^4, Im z^4],
[Im z^4, -Re z^4]], z = q1 + (unit) q2, as on day 2.
K1.1 NOT FIRED. The normalisation is fixed: the total on-shell term is
    -(k.l)^2 ( id + (ell^4/4) S(z^4) ),   S(z^4) the trace-free symmetric map above.
Cross-check against a scalar (by hand, to be put in the proof): for hb = id - (eps/2) f chi P_k the derived
inverse metric is exact, eta - eps f chi k k (P_k P_k = 0), so a scalar obeys box phi = eps f chi (k.grad)^2 phi;
the graviton's N-part obeys box h_sw = -2 C_N = f chi (k.grad)^2 w: the same equation, so the same delay.
Expected consequence (R3, next): the wave leaves translated along k by (1/2) X f(b), X the integral of chi.

### I1 result 2 (COMPUTED, exact; work/A/i1_gauge.py, i1_lambda.py): gauge, off shell, controls
- Gauge (K1.2 NOT FIRED): Einstein's on-shell matrix is unchanged, exactly, when the plane-fronted leg is changed
  by a displacement at its momentum (three xi), when the wave leg is (two xi), and when either leg gets an
  antisymmetric (rotation) part (a generic bivector); <n', G1_p[X]> = 0 for generic X, so the second-order
  parametrisation does not matter. Model D's term is built from first-order curvatures, which vanish on
  displacements (one line). Both cross terms are conserved, C_p(p) = 0, on and off shell at the points run.
- The variable of the front (lambda, with chi = e^{lambda u}): Einstein's pairing does not depend on lambda at
  all: M_E(lambda) = -(k.l)^2 id. Model D's does, linearly:
      M_D(lambda) = -(1/4)(k.l)^2 S(q) - (1/4)(k.l)^2 Q(q) Q(p) id,   Q(p) = 2 (k.l)(lambda - lambda_0).
  So the term in the derivative of the front function is a multiple of the identity times the transverse
  Laplacian of the profile: it drops on shell, and it is zero for a harmonic profile (K1.3, first prong, NOT FIRED).
- Controls (K1.5): the same pipeline returns a trace-free map for model D; with the wave leg off the free
  directions (P_m1, and sym(m1, lbar)) Einstein's term gives [[-1/2, 0], [0, 0]], not the identity. So the
  pipeline can return something other than the identity. Helicity one and model C: not run by me (B's).

### I1 result 3 (PROVED, short): from the on-shell term to the field behind the front
(1) For every p and every symmetric trace-free eps with eps(p) = 0: E_p[eps] = (1/2) Q(p) eps, and E_p is symmetric
    for the pairing. So any solution of E_p[h_sw] = -C_p has (1/2) Q(p) <n', h_sw> = -<n', C_p>: the components of
    the bilinear second-order field along the outgoing free directions obey a scalar equation, in every gauge and
    parametrisation. No constrained component enters (K1.3, third prong, NOT FIRED): they are in h_sw, but the
    pairing with n' does not see them.
(2) (1/2) Q(p) = (k.l)(lambda - lambda_0). With chi general, <n'_a, h_sw> = A_ab(u) e^{(l+q).x} and
    (k.l)(d/du - lambda_0) A = -M(d/du) chi. Write M(lambda) = M(lambda_0) + (lambda - lambda_0) M_1(lambda). The
    solution that vanishes before the front is A = -(1/(k.l)) [ M(lambda_0) X_0(u) + M_1(d/du) chi(u) ], with
    X_0' - lambda_0 X_0 = chi. The second term lives on the front. Behind it A = -(M(lambda_0)/(k.l)) chi^(lambda_0)
    e^{lambda_0 u}: a free wave at the null momentum p_0, amplitude = the ON-SHELL pairing. Exact for any front
    function, at first order in the plane-fronted field.
(3) Einstein: A = (k.l) X_0 id. Model D: A = (k.l) X_0 (id + (ell^4/4) S(q)) + (ell^4/2)(k.l)^2 Q(q) chi id.
(4) Thin front (lambda_0 times the thickness small, that is thickness x |Q(q)| / (2 k.l) small): X_0 -> X =
    integral of chi. The wave part is n e^{l.x} (1 + (X/2)(k.l)(f + (ell^4/4) S(d) f) ) at the front, which is
    the first order of the wave translated along k by
        (X/2) ( f(b) id + (ell^4/2) D^4 f(b) )     on a harmonic profile (S = 2 x trace-free part of D^4).
    In the stored classification: alpha = X/2, gamma = X ell^4 / 4, alpha' = gamma' = 0. For the logarithmic
    profile -kappa log|y|^2 the trace-free part has eigenvalues +-(X/2) 24 kappa ell^4/|b|^4, and equals the
    difference of the common part from its value at b_0 where |b|^4 |log(|b|/|b_0|)| = 12 ell^4.
What is NOT proved: reading a first-order change as a displacement of the front (the exponentiation); the
polarisation tilt n -> n' (relative order |q|/(k.l)); the matter term T_2 of the plane-fronted field's source
(named hypothesis); anything beyond first order in the plane-fronted field. (DL) holds in this first-order,
thin-front sense for both theories; it is not derived beyond it.
Entity in preparation: synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order

### I1 result 4: the entity, and corrections after B's "For A"
Filed: store/claims/synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order
(title "A wave of the two free directions across a plane-fronted field, at first order"; status proved; uses
nothing; about the stored definition of the gravitational field; transport-absent).
- The proof of Einstein's identity is not a grid of 75 points any more: the pairings of the bilinear term with the
  FIXED maps n_a, T_j = sym(m_j, k), P_k are polynomials of total degree two in (q1, q2, lambda), and they are the
  constants -(k.l)^2 delta_ab, 0, 0 on ten points that fix such a polynomial. n_a' = n_a - c T + c^2 P_k then gives
  M_E = -(k.l)^2 id identically. Model D's identity: degree (6, 6, 2), grid 7 x 7 x 3.
- A correction to result 2 above: OFF the cone a displacement or rotation part of the plane-fronted leg DOES change
  Einstein's pairing, by Q(p) times a matrix independent of lambda (for xi = e_1: Q(p) [[-1, -1/2], [1/2, -1]]). So
  "M_E does not depend on lambda" is a property of the symmetric representative -P_k/2, and the invariant is the
  value on the cone. K1.2: not fired on the cone; off the cone the dependence is exactly a field proportional to the
  front function, which the pole-and-remainder step puts on the front. (My first run of the gauge test was on the
  cone only; the off-cone points found this.)
- B item 2 (identification): taken. The outgoing directions are the incoming ones carried by the rotor
  1 + (1/2) k v, v = -q/(k.l), which fixes k and carries l to p_0; "identity" is relative to that; the invariant
  statement (equal singular values) is in the formal level.
- B item 3 (wave-leg gauge): taken; exact for outgoing directions with n'(k) = 0, otherwise a multiple of Q(q).
- B item 4 (oblique): the setting takes m_j orthogonal to l; a q not orthogonal to l is the same component with
  lambda shifted (q = q~ + c k). Stated in the formal level; no oblique point added to the check (B ran three).
- B item 5: model C is listed as not run. B item 6: wording corrected here: the first-order translation is PROVED
  under (NS); "(DL) holds" is not claimed, the reading as a delay is argued. B item 7: B's reading of the published
  four-dimensional result gives |gamma_published| = 4 ell^4 by B's dictionary; not put in the entity as a check.

## I3 results, first half (an account; superseded by the second half below)
What was done. Inventory of the stored numbers (K3.2): quantity.heaviest-neutrino-mass@1 (m_3 about 0.050 eV),
pred.neutrino-mass-sum-floor@3 (sum about 0.059 eV, a live prediction under Premise (H)),
quantity.reduced-planck-mass@1 (2.435 x 10^18 GeV), synthesis.untuned-fit-caps-lightest-heavy-neutrino@2 (cap
7.3 x 10^8 GeV under (EW) and a representative untuned fit), neutrino.r-descent-reheats-below-lower-heavy@1 (a
postulate). The light mass map enters the rate only through Tr(m m~) = the sum of the squares of the light masses,
so no mixing data is needed (route R3): m_3^2 <= Tr(m m~) <= (sum of the masses)^2, that is between 0.0025 and
0.0035 eV^2 with the stored numbers.
Literature, READ IN THIS SESSION through the fetch tool: Buchmuller, Di Bari and Plumacher, "Leptogenesis for
pedestrians", arXiv:hep-ph/0401240, ar5iv page, characters 0 to 200000 of about 890000 (sections 1 to 2.3.2):
the conventions (v = 174 GeV, M_Pl = 1.22 x 10^19 GeV, g_* = 106.75), the expansion rate (its eq. 3), the
washout as W = W_0 + Delta W with Delta W depending on M_1 mbar^2, mbar^2 the sum of the squares of the light
masses, and the inverse-decay term (its eq. 27). I did NOT reach the formula for Delta W (the tool's two parts
stopped before it). FROM MEMORY: Delta W = (omega/z^2)(M_1/10^10 GeV)(mbar/eV)^2 with omega about 0.186. B read
the formula in session (attack-B.md: omega = 9 sqrt5 M_Pl 10^-8 GeV^3/(4 pi^{9/2} g_l sqrt(g_*) v^4)); my memory
of the prefactor was 3 sqrt5 and gives 0.05, so my memory is not to be used and B's reading stands.
ARGUED (from the published coefficient, not derived here): Gamma/H = z Delta W = omega (T/10^10 GeV)(mbar/eV)^2 =
T/T_W with T_W = 10^10 GeV/(omega mbar^2/eV^2), between 1.5 x 10^13 and 2.2 x 10^13 GeV for the stored masses
(B's enclosure 1.48 to 2.19 x 10^13 agrees). Against ten times the stored cap, 7.3 x 10^9 GeV, the margin is more
than three orders; the total change of B - L after a descent reheating at T_R is of order T_R/T_W, at most about
5 x 10^-5 at the cap.
What failed, and why nothing is filed. Claim (a), the amplitudes and cross-sections in the spacetime algebra with
the stored Majorana element, was not attempted: the day went to I1. Without it the coefficient is the published
one, and an entity would rest on an import, which this run may not make. So: K3.1 would NOT fire on the published
coefficient (margin about 2 x 10^4), but that is an argued statement with a coefficient read by B, not a stored
result. Clause (d) (the on-shell side) not touched by me; B's point 11 (Premise (R) with equality allowed does not
keep the heavy pair out of the plasma; a sufficient form is T_desc <= min(alpha, M_3)/15) is the sharper finding
and I have not checked it.
Answers to B's items 8 to 12: I have no independent coefficient, so no factor to report (8, 9); agreed that the
conclusion follows from the cap and not from (R) alone (10); (11) not checked by me; (12) agreed, the expansion law
is to be a named hypothesis with the non-reduced Planck mass.

## I2 results (no entity filed by A; not computed)
Not reached. No computation was made on the explicit map, the ratio of the two constants or the match with (AF).
The plan above stands as written. B's item 13 changes it: the reciprocal keeps each tube-point space, the maps that
exchange the two are a reflection of a spatial direction (antilinear) and x -> -x (linear), both outside the
identity component, so a ratio "fixed by a stored map" would be fixed by the hypothesis that a reflection is an
isometry. My route R3 (C_{+I_4} composed with the inverse of C_{-I_4}) is the first thing to compute next: whether
it is x -> -x up to a constant. K2.1 to K2.6: not tested by me.

## I3 results, second half (entity filed)
Filed: store/claims/synthesis.washout-of-b-minus-l-by-heavy-singlet-exchange-at-low-energy-in-a-thermal-plasma
(title "Change of B - L by heavy-singlet exchange at low energy in a thermal plasma"; status proved; pins
neutrino.seesaw-what-gauge-invariance-proves-what@4, clause (3), the block inversion; transport-absent).
Stored statement used, exactly: the light block -m_D M_R^{-1} m_D^T of that clause, to identify the coefficient of
the contact term, kappa = Y M_R^{-1} Y^T = -2 m / v^2 with m_D = Y v/sqrt2 and the stored v = 246.22 GeV. Through
the pin the result holds given that theorem's Premise (M). Everything else is restated as explicit numbers and is
in lineage.motivated_by (the inheritance theorem, (R), the cap, the Majorana element, the stored tree
cross-section whose conventions are followed).
Results, each with its label.
(i) PROVED (tree level): (k - M)(k + M) = Q(k) - M^2; between two vertices of one chirality P (k + M) P = M P, so
    the exchange coefficient is sum_i Y Y M_i/(M_i^2 - q), which is kappa at q = 0 with an explicit bound on the
    difference; the contact term (1/2) kappa (l eps H)(l eps H); it changes L by two and not B.
(ii) PROVED: |M|^2 = |kappa_ab|^2 (eps eps + eps eps)^2 x 4<P p1 p2>_0 = ... x 2 p1.p2 (first class) or 2 p1.p3
    (second class); the doublet sum is 12.
(iii) PROVED: summed cross-sections 3 |kappa_ab|^2/(8 pi) = 3 |m_ab|^2/(2 pi v^4) for each class.
(iv) PROVED under classical statistics, flavour potentials, no potential of the rung doublet: reaction densities
    (3/16) and (3/8) T^6 Tr(kappa kappa~)/pi^5; dL/dt = - sum_a Gamma_a L_a with
        Gamma_a = 3 (m m~)_aa T^3 / (pi^3 v^4)  <=  Gamma_max = 3 mbar^2 T^3/(pi^3 v^4).
    The bookkeeping (the factors 1/2 for identical particles, which process is the reverse of which) is checked by
    enumerating every process on an example.
(v) PROVED under the radiation expansion law with the non-reduced Planck mass, g_* = 427/4 and
    (0.050 eV)^2 <= mbar^2 <= (0.060 eV)^2: Gamma_max/H = T/T_W, T_W^2 = 4 pi^9 g_* v^8/(405 M_P^2 mbar^4),
        1.48 x 10^13 GeV < T_W < 2.14 x 10^13 GeV   (exact rationals, 333/106 < pi < 355/113);
    T_W > 20000 x 7.3 x 10^8 GeV. Change of B - L after reheating at T_R: at most c (T_R/T_W) x the largest
    sum_a |L_a|; with the asymmetry in the doublets (hypothesis (D)) the relative change is below c/(20000 - c) at
    the cap: 1/19999 for c = 1, 1/1999 for c = 10.
My coefficient against B's converted published one: B has Gamma = 3 mbar^2 T^3/(pi^3 v^4) (g_l = 2, v stored).
Mine is 3 (m m~)_aa T^3/(pi^3 v^4) for the lepton number of flavour a. They agree as a bound, and exactly when the
light block has rank one along the flavour that carries the asymmetry; with equal potentials in three flavours
the damping of the total is Tr/3, three times slower than the published form. The difference is traced to one
line: the published normalisation divides the rate summed over all flavours by the density of one doublet
flavour (g_l = 2). My T_W formula is identical to B's as a rational expression (checked). My upper end 2.14 is
below B's 2.19 because I take m_3 = 0.050 eV without its uncertainty. Both classes of processes are included
(the published number includes both; my derivation has them in the ratio gamma_B = 2 gamma_A).
What is NOT in the entity, plainly: quantum statistics are not bounded (the factor c stands for them, for the
rung doublet's potential and for redistribution among other species); the on-shell side (clause (d)) is only a
sentence in the Reading; the individual flavour equations are not derived (only the total); (LE) fails near the
lower heavy scale, so the result needs T_R well below it, which the cap gives only together with (R)'s scale
being far above the cap or B's strengthened form. The low-energy elimination of the singlet is done at tree level
with the GA line; the vertex factor is derived by counting assignments, in words.

## Gates on the filed entities (final files)
synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order:
tp.lint 0 errors, 0 warnings (six check functions, each under 3 s); tp.checkone all 6 checks passed;
colony/check4.py 0 errors, 0 other findings, check result pass; tp.mutants run once on the final checks, every
function "ok" (survivors: 4 of 8 sampled in the first check, 1 or 2 of 8 in four others, 0 in one; they are
sample-list literals whose perturbed values still satisfy the identity, and two initial counters). Logs in
work/A/*-i1.log. Not run: the store-wide layers 1 to 3 (W215 cannot arise: no premise is pinned).
synthesis.washout-of-b-minus-l-by-heavy-singlet-exchange-at-low-energy-in-a-thermal-plasma: tp.lint 0 errors,
0 warnings; tp.checkone all 5 checks passed; colony/check4.py 0 errors, 0 other findings; tp.mutants run once,
every function "ok" (6 survivors of 40 sampled). Logs in work/A/*-i3.log.

## Kill conditions: fired or not, each with its evidence
I1.
- K1.1 NOT FIRED. Einstein's cross term paired with the outgoing free directions is -(k.l)^2 times the identity for
  every q and lambda (proved: degree two, ten points, exact; entity clause (ii); B agrees by a route that does not
  use the stored second-order map or lib/gtg.py).
- K1.2 NOT FIRED on the cone; FIRED in the form "off the cone". On the cone: unchanged under displacements and
  rotation parts of either leg (computed on samples; not proved in general by me). Off the cone the plane-fronted
  leg changes the pairing by Q(p) times a matrix. The list of what is invariant: the value on the cone; model D's
  term everywhere (it is built from first-order curvatures).
- K1.3 NOT FIRED. The term in the derivative of the front function is, for model D, -(1/4)(k.l)^2 Q(q) Q(p) id: a
  multiple of the identity and of the Laplacian of the profile, on the front only; Einstein's symmetric
  representative has none. The constrained components do not enter the pairing with the outgoing directions (entity
  clause (i), proved). The first-order transport is the equation (k.l)(d/du - lambda_0) A = -M(d/du) chi (proved).
- K1.4 NOT FIRED. Model D's trace-free coefficient is gamma = X ell^4/4 against alpha = X/2; it does not vanish. It
  is of zeroth order in the wavelength, as the common part is; what is dropped in the thin-front limit is of
  relative order w |Q(q)|/(2 k.l), and the tilt of the polarisations of order |q|/(k.l).
- K1.5 PARTLY MET. The pipeline returns a trace-free map for model D and a non-identity for two wave legs off the
  free directions. Helicity one and a scalar were not run by me (B ran them: common operator); the scalar is in the
  entity only as an argued remark. Model C not run (stored at first order only).
- K1.6 MET in the wording: title, one-liner and note say computed, tested in one theory, not excluded, (Q') not
  derived, resolvability not decided.
I2. K2.1 to K2.6: not tested (idea not reached).
I3 (second half; the first-half lines are replaced).
- K3.1 NOT FIRED. T_W > 1.48 x 10^13 GeV with a derived coefficient, more than 20000 times the stored cap (the
  registered margin was ten).
- K3.2 NOT FIRED for the masses (only the sum of squares, enclosed by explicit numbers that the stored quantities
  give); the convention of v and the non-reduced Planck mass are stated; the expansion law is a named hypothesis
  (X) because it is not a stored claim: in that sense the second prong fired and was handled as registered.
- K3.3 FIRED as registered: the result is for classical statistics, labelled; no rational bound on the quantum
  correction is proved; clause (v) holds for any rate up to ten times larger.
- K3.4 NOT FIRED. Derived 3 (m m~)_aa T^3/(pi^3 v^4) against the published 3 mbar^2 T^3/(pi^3 v^4) as read and
  converted by B: equal as a bound, equal exactly on a rank-one light block along the flavour; the difference is
  the flavour weight, traced to the normalisation by one doublet flavour. My own reading of the paper did not
  reach the formula; the comparison rests on B's reading.
- K3.5 MET in the wording: title, one-liner and note name the conditions; the note says it does not prove the
  inheritance and that the smallness follows from the cap and not from (R) alone.
- K3.6 MET: the line and the chirality element are in the spacetime algebra with the unit in front of the
  product; phase-space and thermal integrals are scalar integrals in the proof; no outside_ga declared.

## Unexpected links
- The pairing with the outgoing free directions turns the second-order tensor equation into a scalar equation in
  one line (E_p is symmetric and multiplies trace-free maps that annihilate p by Q(p)/2). The same line is the
  stored statement that the exchange between conserved sources has at null momentum the pole of the two free
  directions and no other; here it is used off the cone as well.
- Einstein's bilinear term pairs to a CONSTANT with the fixed maps n_a, sym(m_j, k), P_k: it does not depend on the
  momentum of the plane-fronted component at all in the symmetric representative. That is the second-order form of
  the stored remark that the plane wave in the Kerr-Schild representative has no quadratic part.
- The rotor that carries the incoming free directions to the outgoing ones is the stored 1 + (1/2) k v of the
  four-models result, clause (i), with v = -q/(k.l): the deflection of the wave is that null rotation.
- Model D's trace-free part exchanges the two helicities (weight four under transverse rotations), as the stored
  classification says any polarisation dependence must; decision 9 of day 2 ("no exchange of the two helicities at
  first order in a plane-fronted field" as a candidate for (Q')) now has an exact coefficient to act on.

## Proposed text for the open-problem records
op.einstein-from-the-field-theory, `known`, new paragraph:
"(17 December 2026.) The two items listed as not done on 15 December are done at first order in the plane-fronted
field (\claimref{synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order}; proved,
under the named hypothesis (NS) that the bilinear part of the matter's stress is left out). The part of the second
order of the Einstein map bilinear in a component of a plane-fronted field and a wave of the two free directions,
paired with the outgoing free directions, is $-(k \cdot l)^{2}$ times the identity for every transverse momentum
and every front function; the term of the stored model D in the same pairing is a trace-free map of the fourth
power of the transverse momentum plus a multiple of the identity that vanishes on the cone. The pairing obeys a
scalar equation, whose retarded solution behind the front has the pairing on the cone as its amplitude; behind a
thin front the wave is, to first order, translated along $k$ by $\tfrac{X}{2}(f(b) + \tfrac{\ell^{4}}{2}D^{4}f(b))$.
So the stored classification under (DL) passes its test in Einstein's theory ($\alpha = X/2$, nothing else), and
model D has $\gamma = X\ell^{4}/4$: opposite translations of size $12X\kappa\ell^{4}/|b|^{4}$ for the two
polarisations on the logarithmic profile. Not done: the step from a first-order translation to a signal, the
matter's bilinear stress, the regime in which the trace-free part is resolvable, the cone. Model D is not excluded
and (Q$'$) is not derived. The success clause is not met and the status is unchanged."
op.matter-asymmetry-origin, `known`, new paragraph:
"(17 December 2026.) The rate of the exchange of virtual heavy singlets is derived
(\claimref{synthesis.washout-of-b-minus-l-by-heavy-singlet-exchange-at-low-energy-in-a-thermal-plasma}; proved,
for a thermal plasma with classical statistics, the radiation expansion law and energies far below the heavy
masses): the lepton number of flavour $\alpha$ is damped at $3(m\tilde m)_{\alpha\alpha}T^{3}/(\pi^{3}v^{4})$,
which is $T/T_{W}$ of the expansion rate with $T_{W}$ between $1.48$ and $2.14 \times 10^{13}$ GeV. Below the
stored cap on the reheating temperature the change of $B - L$ is under one part in $19999$ (under one in $1999$
if the true rate is ten times larger). So on the branch of the stored cap, hypothesis (W) of the inheritance
theorem holds for the exchange of virtual singlets as a consequence of the cap; it does not follow from Premise
(R) alone. Not covered: singlets on the mass shell, for which Premise (R) with equality allowed is not sufficient
(argued, run of 17 December), quantum statistics, non-thermal injection, hypotheses (T) and (Gr)."
op.gravitational-field-at-null-momentum: no text proposed by A.

## What the maintainer would change, exactly
- store/open_problems.yaml, op.einstein-from-the-field-theory: add the paragraph above to `known`; in the attack
  item of 30 November replace "It needs the field beyond second order, which no stored model has" by "At second
  order the first-order translation is computed (17 December); what it needs now is the step from a translation to
  a signal and the cone".
- synthesis.delay-maps-across-a-plane-fronted-field-see-the-profile-and-its-fourth-derivatives-only: a pointer in
  its note ("the coefficients for Einstein's theory and for model D at first order are in ...") (wording only).
- synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models, clause (viii): a
  pointer to the new entity for the bilinear term on a plane-fronted component (wording only).
- synthesis.conditional-inheritance-of-b-minus-l-and-the-conversion-coefficient-as-a-gram-ratio: a pointer in its
  note to the new result on the off-shell rate (wording only; its hypotheses are Leon's to change).
- store/open_problems.yaml, op.matter-asymmetry-origin: add the paragraph above to `known`.
- Nothing else. No entity, premise or convention is changed by this run's entities.

## Next steps per thread
Thread 1, Einstein.
- Prove the gauge statement of clause (iv) for Einstein's term in general (it is computed on samples): one page
  from clause (iv) of the stored second-order result, or a degree argument as for clause (ii).
- The bilinear part of the matter's stress, (NS): for a null dust source of the plane-fronted field, compute it and
  show it pairs to zero with the outgoing directions away from the source, or find what it adds.
- Second order in the plane-fronted field for one wave (does the first-order translation exponentiate): the
  exact plane-fronted field is linear in the profile, so Einstein's case is the exact wave equation on it (B's
  route); model D needs its third-order term, which is not stored.
- The regime: with the criterion B read (an advance counts only if it exceeds the inverse frequency inside the
  regime of validity), state the inequality on ell, b, kappa X and k.l under which the trace-free part is resolved,
  and whether first order in the field can hold there.
- A class statement: within conserved gauge-invariant self-sources with a length, is gamma never zero?
- Helicity one on the same field, in the store's own Maxwell coupling.
Thread 1, the storey: the plan of I2 above, starting from C_{+I_4} C_{-I_4}^{-1} against x -> -x.
Thread 6: the off-shell rate is filed. Next: the on-shell side as a theorem (inverse decays with the stored
masses; B's form T_desc <= min(alpha, M_3)/15); a rational bound on the correction from Fermi and Bose statistics;
the rung doublet's potential and the redistribution among species (the factor between the doublets' lepton number
and B - L); the flavour equations beyond the total.

## Decisions for Leon
1. Einstein record: add the paragraph proposed above and reword the attack item of 30 November. Recommendation: yes.
2. (NS), leaving out the bilinear part of the matter's stress: keep it as a named hypothesis of the new result, or
   ask for it to be computed for a null dust source before the result is relied on. Recommendation: compute it next.
3. Day 2's decision 9 ("no exchange of the two helicities at first order in a plane-fronted field" as a named
   candidate for (Q')): the new result gives it an exact content (gamma = 0 in the stored classification).
   Recommendation: name it as a candidate now; it is a hypothesis of the strength of what it excludes.
4. Day 2's decision 1 (the cone beyond first order): unchanged and still needed before any statement that model D
   violates the requirement. Recommendation unchanged.
5. Thread 6: the rate is now derived in the store's terms, so no import is needed. Decide whether hypothesis (W)
   of the stored inheritance theorem is reworded to "(W) for singlets on the mass shell" with the off-shell part
   cited as proved under the cap. Recommendation: yes, after the referee has read the new entity.
5a. Premise (R): B finds that with equality allowed it does not keep the heavy pair out of the plasma. Restate it
   with a margin (T_desc <= min(alpha, M_3)/15) or keep it and name the margin as a further hypothesis.
   Recommendation: restate with the margin; it is Leon's premise to change.
5b. The expansion law of a radiation plasma is used by several stored entities and is not a stored claim. Import
   it as a Fact (standard), with the non-reduced Planck mass. Recommendation: yes.
6. Pointers (wording only) in the two stored entities listed above. Recommendation: yes.

