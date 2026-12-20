# attack-TA: run 2026-12-20-anomaly-stage (angle A, constructive)

Status of this file: EARLY VERSION, written after lookups and before any script was run. Sections 1 to 4 are the
registration (what was read, routes, choice, how each kill condition is tested). Results are appended under
"RESULTS" and the five closing sections are kept current.

Disclosure. While reading I did algebra by hand (no machine): the free term of the stored density written in H,
the substitution H = w^2, and a rough redo of the pre-test's temperature (about 7e9 GeV). These decide nothing
and are redone exactly below; they did shape the routes.

## 1. Orientation (lookups made; no computation)

Read in full: BRIEF, POLICIES, RUN.md, the conventions (gravity section, units, language);
synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall v1 (entity, proof, check, coverage);
op.descent-state-and-spectrum (statement, known, attack items, the rule for a future index match);
synthesis.red-tilt-criterion-on-power-law-stages-and-the-index-ledger-of-the-stored-sources v1 (form (E), clauses
(i), (ii), (v)); neutrino.r-descent-reheats-below-lower-heavy v1; synthesis.untuned-fit-caps-lightest-heavy-neutrino
v2; synthesis.imported-planck-2018-lcdm-parameters v3; TB's early findings file.

Conventions copied from the stored entity (to be used unchanged): units hbar = c = 1, Mbar^-2 = 8 pi G; spatially
flat Robertson-Walker gauge field hb^-1(g0) = g0, hb^-1(gi) = a(t) gi; H = adot/a; field strength in the store's
sign (de Sitter R(B) = (Lambda/3) B), scalar R = 6(addot/a + H^2) = 6(Hdot + 2 H^2); trace of the expected stress
rho - 3P = alpha E + b Box R with E = 24 H^2 addot/a and Box R = Rddot + 3 H Rdot; field equation on g0:
3 Mbar^2 H^2 = rho = C/a^4 + 6 alpha H^4 + b (H Rdot - R^2/12 + H^2 R); trace of the equation:
R = (alpha E + b Box R)/Mbar^2; alpha = 127/(720 pi^2) (weight 1016), 7/(40 pi^2) without the scalars (1008).

## 2. Which stored results each clause uses, hypotheses checked one by one

(A) uses the stored equation, clause (iii), under its hypotheses (A) [free conformally covariant content, Hadamard
homogeneous isotropic state, trace alpha E + b Box R on Weyl-flat fields] and (E) [whole expected stress as the
source, cosmological constant neglected]. Both are taken unchanged. The stage is a Robertson-Walker field
(Weyl-flat), so (A) applies to it as stated. Stored clause (iv) (the two ranges of b with a power-law balance) and
(v) (the root H^2 = Mbar^2/(2 alpha) at C = 0, b = 0) are compared with, not used in proofs.
A point to settle and state plainly: under (A) exactly the content is conformally covariant and free, so C is
a constant of the state and nothing converts the oscillating scalar curvature into radiation. The join to the
radiation field is therefore expected to need content OUTSIDE (A): the stored entity itself says the doublets at
the stored tree-level coupling xi = 0 fall outside (A). To be decided by the equation (does the oscillating
phase redshift slower than C/a^4?), not assumed.
(B) uses the form (E) and the index 3 - 2 nu of the red-tilt criterion (clause (i)), and the stored A_s of the
Planck import. The spectrum of the stage is not a stored result: it enters as hypothesis (SR).
(C) uses the stored content (48 Weyl, 12 vectors, 8 real scalar components, g = 116: clauses (ii), (vi) of the
stored entity), the stored statement that the doublets are at xi = 0 at tree level, Premise (R) and the stored cap
7.3e8 GeV (compared with, never assumed). The decay rate enters as hypothesis (DR).
(E) uses the stored Planck values n_s = 0.9649 +- 0.0042 and A_s = (2.100 +- 0.030)e-9.

Prior art (all of it; nothing here is claimed as new physics): the de Sitter root and the stage, Starobinsky 1980;
the spectrum, Mukhanov and Chibisov 1981, Starobinsky 1983; solutions of the anomaly-corrected equation,
Fischetti, Hartle and Hu 1979, Anderson 1983; the decay of the oscillating curvature, Zeldovich and Starobinsky
1977, Vilenkin 1985, Gorbunov and Panin 2010. At the time of writing all FROM MEMORY. Sources I intend to read on
the web and then flag "read": a review with the perturbation formulas of f(R) models (De Felice and Tsujikawa
2010), Gorbunov and Panin arXiv:1009.2448 for the rate, the ACT DR6 abstract for the newer index.

## 3. Routes

R1 (the problem's own: the stored equation, solved). Write the free term in H; find the variable in which the
equation with alpha = C = 0 is a damped oscillator; prove a trapping region for Hdot + M^2/6 that includes alpha
and C; get H(t), the e-fold count with two-sided bounds, the end, the oscillating phase by averaging. Then the
spectrum under (SR) through the stored criterion, b from the stored A_s, the decay under (DR), the temperature,
N, the numbers. Delivers every clause of the target. Needs (SR) and (DR) as named hypotheses. Fails if the
equation has no such region for the stable sign (then K1 fires).
R2 (from another subject: the stored mode equation (E) of the red-tilt criterion). Put the stage's curvature mode
into the stored form with slowly varying (f, kappa, P) and read index and running from the stored clause (i).
Delivers the index and running from stored terms given only the kinetic weight of the mode; the amplitude still
needs (SR). Fails if the stage's mode equation is not of the stored form even locally.
R3 (my own: the conformally related scalar-field description). Map the equation to a minimally coupled scalar
with an exponential-plateau potential and quote slow-roll results. Delivers the literature's formulas quickly.
Rejected as the main route: it replaces the stored equation by another description, needs a field the store
does not hold, and every step would be an import; kept only as a cross-check of numbers.
Choice: R1, with R2 inside it for clause (B). Reasons: it stays in the store's variables and sign conventions,
the proofs are short, and what is not derived is isolated in two named hypotheses.

## 4. Kill conditions I test, and how (registered before computing)

K1: (a) linearise the trace equation about the flat field in the store's sign; the stable sign is the one for which
the scalar mode oscillates; compare with stored clause (iv). (b) For that sign prove or refute an invariant region
with Hdot within a stated fraction of -M^2/6 over a range of H giving at least 60 e-folds, alpha and C included.
(c) The join: compute the mean expansion law after the stage and compare the redshift of the oscillation with
a^-4. K1 fires if (a) and (b) cannot hold for one sign, or no stage of 60 e-folds exists. If the stage exists but
under (A) exactly it is NOT followed by the radiation field, that is reported as what it is: the join is not a
consequence of (A) and (E) and is bought by (DR) on content outside (A).
K2: T from (DR) for the stored content, convention stated before the number: T_r is defined by
(pi^2/30) g T_r^4 = 3 Mbar^2 Gamma^2 (the radiation density equal to the total density when H = Gamma), g = 116.
A second convention (mean H = 2/(3t) at t = 1/Gamma, a factor (2/3)^(1/2) lower) is reported beside it, and the
count of scalar components (8, or 4 if one doublet is heavier than M/2). Fires if T_r > 1.46e9 GeV in every
reading within the stored content at xi = 0.
K4: n_s and r for the N of (C) against [0.9523, 0.9775] and 0.036; exposure against 0.9743 +- 0.0034.
K5: whether N is fixed by (C) with no second choice; the sign and the start of the stage as further choices.
K7: per clause, transport-essential / convenient / absent. Expected: absent throughout.
K3 and K6 are TB's; I report only what my clauses imply for them.

Checks planned (exact arithmetic): series identities for the free term in H and in w; the Lyapunov identity; the
identity for u = Hdot + M^2/6 with alpha and C; barrier inequalities at rational points; exact Taylor jets of a
stage solution; the averaging coefficients as exact trigonometric means; rational enclosures (pi, ln, exp from
lib/series.py) of b, T_r, N and the predicted numbers. Numerical integration (floating point) only in scratch and
quoted in proof text as such.

----------------------------------------------------------------------------------------------------------------
RESULTS (appended as they are obtained)

## R0. Interim results, 1 (hand algebra plus floating-point scratch work/TA/stage_numeric.py; NOT yet evidence)

Sources now READ on the web (ar5iv copies): De Felice and Tsujikawa, f(R) theories, arXiv:1002.4928, Eqs. (3.9) to
(3.14), (3.31), (7.37), (7.38), (7.50), (7.58), (7.59), (7.69) to (7.73) (signature (-,+,+,+), R = 6(2H^2 + Hdot),
reduced mass M_pl and non-reduced m_pl both used); Gorbunov and Panin, arXiv:1009.2448, Eqs. (1), (7), (8), (9),
(10) (reduced Planck mass; rate into a pair of light scalars mu^3/(192 pi M_P^2) per scalar, no conformal coupling;
T_reh = 4.5e-2 g^(-1/4) (N_s mu^3/M_P)^(1/2), 3.1e9 GeV for N_s = 4, g = 106.75, defined at equality of the two
densities). Still from memory: Starobinsky 1980, Mukhanov and Chibisov 1981, Starobinsky 1983, Vilenkin 1985,
Zeldovich and Starobinsky 1977, the anomaly channel into vectors, the ACT DR6 numbers.

(A), by hand, to be proved and checked below:
- Free term in H: H Rdot - R^2/12 + H^2 R = 6 H Hddot + 18 H^2 Hdot - 3 Hdot^2. Stored equation on g0:
  3 Mbar^2 H^2 (1 - x) = C/a^4 + b (6 H Hddot + 18 H^2 Hdot - 3 Hdot^2), x = 2 alpha H^2/Mbar^2.
- Sign: linearised trace equation about the flat field b Box R = Mbar^2 R. b < 0: oscillation at M^2 = Mbar^2/|b|
  (stable). b > 0: growth at rate Mbar/sqrt(b) (unstable). The stable sign b < 0 is the FIRST range of stored
  clause (iv) (power-law exponent 0 < p < 1/2). So |b| = Mbar^2/M^2 and b = -Mbar^2/M^2.
- With w^2 = H: w'' + 3 w^2 w' + (M^2/4) w (1 - x) = M^2 C/(12 Mbar^2 a^4 w^3); at alpha = C = 0 a damped oscillator
  with Lyapunov function w'^2/2 + M^2 w^2/8 (derivative -3 w^2 w'^2).
- With u = Hdot + M^2/6: udot + 3 H u = Hdot^2/(2H) + alpha M^2 H^3/Mbar^2 + M^2 C/(6 Mbar^2 a^4 H), right side > 0.
  So 0 <= u <= eps M^2 is forward invariant while H >= H1 if eps > M^2/(216 H1^2) + x0/6 + (radiation share)/2...
  (exact constants in the entity). On it Hdot is within 6 eps of -M^2/6: the stage. E-folds between H0 and H1:
  3 (H0^2 - H1^2)/M^2 <= N <= that/(1 - 6 eps). 60 e-folds need H0 about 4.5 M, about 6e-5 Mbar: x about 1e-10.
  The root H^2 = Mbar^2/(2 alpha) (5.3 Mbar) is NOT used; nothing above the stage is needed; the start (H0, u0) is
  free initial data on an open set. (The pre-test's 1e-12 for the alpha term is at H = M; at the pivot it is
  x = 2 alpha N/(3|b|) = 1.1e-10.)
- THE JOIN (important for K1, and it answers TB's route R3): under (A) exactly, C is constant and nothing damps
  the oscillation of the scalar curvature except expansion. After the stage H = (4/(3t)) cos^2(Mt/2 + phase),
  mean 2/(3t), mean density falling as a^-3, slower than C/a^4. So under (A) and (E) alone the stage is NOT
  followed by the radiation field; the oscillating phase lasts for ever. The join needs content outside (A): the
  doublets at xi = 0, whose state-dependent trace the stored entity already sets aside. K1 as registered ("under
  (A) and (E) ... joined to the late radiation field") therefore fires on its literal wording and does not fire
  with (A) amended for the doublets, which is what clause (C) does through (DR). Reported as that.

Floating-point scratch (to be pinned by rational enclosures where quoted):
- End of the stage (-Hdot = H^2) at H = 0.3863 M; e-folds from H_k to that point = 3 H_k^2/M^2 - 0.09 at H_k = 4.3 M.
- ln(a(t)/a_k) -> 3 h^2 + (1/6) ln h - 1.1437 + (2/3) ln(M t), h = H_k/M, for 1/M << t << 1/Gamma.
- Two-fluid decay: densities equal at Gamma t = 1.054, H = 0.580 Gamma; this reproduces the published coefficient
  4.5e-2 (4.53e-2 here), so the published temperature is "at equality of the densities".
- With the stored A_s = 2.100e-9, 8 scalar components, g = 116, pivot 0.05/Mpc:
  N0 = 3 H_k^2/M^2 = 53.87; M = 3.19e13 GeV = 1.309e-5 Mbar; |b| = 5.83e9 (+-1.4% from A_s; +-0.2% from N0);
  Gamma = 72 GeV; n_s = 1 - 2/N0 = 0.9629; r = 12/N0^2 = 0.0041; running -2/N0^2 = -0.00069.
- Temperature, registered convention ((pi^2/30) g T^4 = 3 Mbar^2 Gamma^2): T_r = 7.0e9 GeV, 9.6 times the stored
  cap 7.3e8 GeV. Other readings: mean-H convention 5.7e9; at equality of densities (published coefficient)
  4.5e9; with 4 scalar components instead of 8: 5.0e9, 4.1e9, 3.2e9. The lowest is 4.3 times the cap and 2.2
  times the K2 threshold 1.46e9 GeV. K2 FIRES in every reading at xi = 0. To reach the cap by the coupling alone:
  |1 - 6 xi| <= 0.104, xi in [0.149, 0.184] (rate scales as (1 - 6 xi)^2, from memory).
  For TB: before H = Gamma the produced radiation is hotter than T_r if it thermalises (largest about
  (Gamma M Mbar^2)^(1/4), of order 3e12 GeV), so "no heavy state ever thermalised" is under more pressure than T_r
  shows; and the stage's own H is 1.4e14 GeV with density scale (3 Mbar^2 H^2)^(1/4) about 2.4e16 GeV, above the
  stored ceiling 6e14 GeV.
- K4: n_s = 0.9629 is 0.5 sigma below the stored 0.9649 +- 0.0042: inside [0.9523, 0.9775], NOT fired; r = 0.0041
  < 0.036. Exposure: 3.4 sigma below 0.9743 +- 0.0034 (ACT combination, from memory/pre-test).
- K5: N0 is fixed by (C) once the content of the decay is fixed (53.9 for 8 components, 53.8 for 4): no second
  number chosen for N. But b itself is fitted (K5 fires in its first sense unless TB finds a stored value), and
  the sign of b and the start of the stage (H0 >= 4.5 M on the slow curve) are further inputs: the sign is fixed
  by stability, the start is an inequality, not a number.

## R1. Status after the first entity (exact checks passing; lint and checkone clean)

Entity 1 written: store/claims/synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient
(status proved with every clause labelled; hypotheses (A), (E) of the stored result, and (SR)). Labels:
(i) free term and stable sign: PROVED given (A), (E). b < 0, the first range of stored clause (iv), balancing
    exponent between 1/2 - alpha/(12|b|) and 1/2. [answers TB item 6: confirmed]
(ii) w^2 = H: w'' + 3 w^2 w' + (M^2/4) w (1 - 2 alpha w^4/Mbar^2) = M^2 C/(12 Mbar^2 a^4 w^3); Lyapunov function;
    saddle for b > 0: PROVED.
(iii) the stage: PROVED given (A), (E), alpha and C included: for eps above
    M^2/(216 H1^2) + alpha H0^2/(3 Mbar^2) + C/(18 Mbar^2 a0^4 H1^2) and below 1/6, the band 0 <= Hdot + M^2/6 <= eps M^2
    is invariant from H0 down to H1; e-folds between 3(H0^2 - H1^2)/M^2 and that over (1 - 6 eps); at
    alpha = C = 0 the sharper bound + (9/100) ln(...). 60 e-folds between H^2 = 21 M^2 and M^2, within 0.28.
(iv) after the stage: ARGUED (first-order averaging, coefficients checked exactly), three numbers numerical
    (end at H = 0.386 M; ln a = N0 + ln(H_k/M)/6 - 1.1437 + (2/3) ln(M t); radiation share falls as 1/a).
    The join is NOT a consequence of (A) and (E): stated in the entity. [TB item 1]
(v) spectrum: COMPUTED given (SR). Exact series give Q N0/(2 Mbar^2) = 1 + 0.33/N0, F M^2/(4 H^2) = 1 + 0.5/N0,
    friction excess of the stored form (E) f = -3 - 2/N0 - 0.72/N0^2; so by stored clause (i) of the red-tilt
    criterion the index is -2/N0. The stage is of the stored form only locally (N0 varies: the running).
    (SR) is stated as a hypothesis about a formula AND about a state and a canonical pair on the scalar
    direction, with the remark that Premise (TT) does not cover it. [TB item 4]
(vi) |b| = N0^2/(24 pi^2 A_s): 5.026e9, 5.862e9, 7.237e9 at N0 = 50, 54, 60 (+-1.43%); M = 3.18e13 GeV,
    H at exit 1.35e14 GeV at N0 = 54; x = (127/45) A_s/N0 = 1.10e-10 exactly (stored content).
Slice [TB item 5]: confirmed, in the Reading (argued): uniform expansion to leading order outside the Hubble
length, contrast not white, index 4 + (n_s - 1).

Exact confirmation of N0 (check of entity 2, rational brackets of logs and pi, the two numerical constants as
brackets): 53.8 < N0 < 53.95 for eight components at xi = 0; 52.4 < N0 < 53.2 for conformal doublets over
0.0070 <= s <= 0.029.
Temperatures, exact brackets: xi = 0, eight components, g = 116: 6.95e9 < T_r < 7.11e9 GeV, 9.5 to 9.7 times the
cap; lowest reading at xi = 0 (four components, published coefficient at equality of densities) 3.13e9 GeV,
4.28 times the cap and 2.14 times 1.46e9. Conformal doublets (TB's reading, (DR2)): 2.1e8 < T_r < 4.4e8 GeV,
0.29 to 0.60 of the cap. [TB item 1: CONFIRMED in exact arithmetic. I get 6.95e9 to 7.11e9 at the N0 fixed by the
matching, your 6e9 to 8e9 is the range over N = 50 to 60.]
The anomaly factor [TB item 2]: I read Gorbunov and Tokareva (ar5iv, through the tool): Eq. (8), (9), the
coefficients 41/6, -19/6, -7 at mu/2, T = 1.4e8 against 3.1e9 GeV ("factor of 20"), which is s = 4 (1.4e8/3.1e9)^2
= 0.0082; the "140 times" does not fit their own temperatures. My estimate from one-loop couplings at 1.6e13 GeV
(from memory: alpha_Y 0.0142, alpha_2 0.0236, alpha_3 0.0272) is s = 0.0080; with the second doublet of the
stored content (b_Y 7, b_2 -3) it is the same to 1% (the colour term is 92% of it). So s is about 0.008 and
inside your bracket; I keep your bracket in the entity and say so.
N and K4 per reading [TB item 3]: xi = 0: N0 = 53.87, n_s = 0.9629 (0.48 sigma below the stored 0.9649), r = 0.0041.
Conformal: N0 = 52.7 to 52.9, n_s = 0.9621, 0.65 sigma below, r = 0.0043. K4 not fired in either.
A point for TB's K2 on the conformal reading (argued, standard, from memory: Giudice, Kolb and Riotto 2001): the
radiation produced before H = Gamma is hotter than T_r if it thermalises, T = T_r (4/(15 Gamma t))^(1/4), about
3e12 GeV (xi = 0) and 6e11 GeV (conformal) a few oscillations after the stage. So in the conformal reading T_r is
below the cap but "no heavy state ever thermalised" is not secured by that alone: the plasma passes through
temperatures a few hundred times the cap on the way down. K2 as registered (the temperature at which the
radiation field begins) does not fire there; the purpose of (R) is still exposed.

## R2. Final state (both entities written; lint, checkone, mutants and check4 clean on each, run under /tmp/gate-0.lock)

Filed (new folders only; no existing store file edited):
1. store/claims/synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient
   (subject quantum-fields; uses the stored trace-anomaly result @1, the red-tilt criterion @1, the Planck import
   @3; 5 checks). Clauses and labels as in R1.
2. store/claims/synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r
   (subject dark-energy; uses entity 1 @1, the trace-anomaly result @1, the Planck import @3; 4 checks; Premise (R)
   and the cap are NOT premises: cited by reference, the cap a literal in the check). Clauses and labels:
   (i) rate for the stored content: COMPUTED given (DR): Gamma = 8 M^3/(192 pi Mbar^2) = M/(24 pi |b|), 70 to 75 GeV.
   (ii) temperature, convention (pi^2/30) g T_r^4 = 3 Mbar^2 Gamma^2, g = 116: COMPUTED:
        (T_r/Mbar)^4 = (540/29) pi^2 A_s^3/N0^6; 6.95e9 < T_r < 7.11e9 GeV.
   (iii) N0 at the pivot from the matching: COMPUTED with two floating-point constants entered as brackets:
        53.8 < N0 < 53.95 (53.87); 53.76 with four components; +-0.006 from A_s. No second choice.
   (iv) numbers: COMPUTED: n_s 0.9626 to 0.9632 (0.9629), r 0.0040 to 0.0042, running -0.00069, |b| = 5.83e9
        (5.67e9 to 6.02e9 with the errors); 0.40 to 0.56 stored sigma below the stored index.
   (v) against Premise (R): COMPUTED: T_r is 9.4 to 9.9 times the cap; for EVERY N0 from 50 to 60, 8.1 to 10.8
        times (no numerical constant involved); lowest reading at xi = 0 more than 4.2 times (3.7 times at
        N0 = 60). Coupling window for the cap: |xi - 1/6| <= 0.0171 to 0.0176.
   (vi) conformal doublets, decay through the gauge anomaly, 0.0070 <= s <= 0.029: COMPUTED given (DR2):
        52.4 < N0 < 53.2, T_r 2.0e8 to 4.5e8 GeV (0.27 to 0.62 of the cap), n_s 0.9618 to 0.9625.
   Reading (ARGUED): what gives; the plasma before H = Gamma; the cone of (R); the towers proviso.
Scratch: work/TA/stage_numeric.py, stage_numeric2.py (floating point), dbg1.py, dbg2.py (pins).

What was NOT established (said in the entities): an error bound for the averaged oscillating phase; the
perturbed field equation with the free term in the store's language ((SR) stays a hypothesis, including its
part about a state on the scalar direction); the rates of (DR); thermalisation; the O(1/N0) corrections (index
lower by about 0.001); any origin for the stage.

## Kill conditions: fired or not, each with its evidence

K1 (no stage). NOT FIRED for the stage; FIRED ON ITS LETTER for the join.
   Evidence: (a) the stable sign is b < 0 (entity 1 (i), (ii): Lyapunov function for b < 0, saddle for b > 0),
   and it is the sign that has the stage; (b) proved invariant band, 60 e-folds between H^2 = 21 M^2 and M^2
   within 0.28, with alpha and C included (entity 1 (iii)); (c) under (A) and (E) exactly the stage is followed
   by the oscillating phase for ever (C/a^4 against a^-3: argued, plus one numerical sample), so "joined to the
   late radiation field" does not hold under (A) and (E) alone. It holds given (DR), on content outside (A):
   the eight doublet components at the stored xi = 0, or interactions. The orchestrator's wording decides how
   this is counted; I report both halves.
K2 (Premise (R)). FIRED for the stored content at the stored coupling xi = 0: T_r between 6.95e9 and 7.11e9 GeV
   against the threshold 1.46e9 GeV (9.4 to 9.9 times the cap 7.3e8); every convention and count at xi = 0 is
   above 3.1e9 GeV at the matched N0 and above 2.6e9 GeV for any N0 up to 60. NOT FIRED if the doublets are
   conformally coupled (2.0e8 to 4.5e8 GeV), which is the coupling (A) itself counts and not the stored
   tree-level reading; there the purpose of (R) is still exposed (plasma at about 4e11 GeV before H = Gamma, if
   thermal; argued).
   What would have to give: (R); or the cap (the untuned fit, or the identification of T15's lower scale with
   the fit's lightest heavy mass); or xi = 0 (to within 0.017 of 1/6); or the route.
K4 (the data). NOT FIRED. n_s = 0.9629 (0.9626 to 0.9632) inside [0.9523, 0.9775], 0.40 to 0.56 stored sigma
   below 0.9649; r = 0.0041 < 0.036. Conformal reading: 0.9618 to 0.9625, at most 0.75 sigma. Exposure (not a
   kill): 3.27 to 3.44 sigma below 0.9743 +- 0.0034 at face value, which is above 3: "refuted at face value by
   that combination, which the store has not imported"; the one paper read on it (arXiv:2511.06640v2) puts the
   tension at about 2 sigma when the model is fitted directly, so the face-value figure overstates it.
K5 (the free number). FIRED in its first form (b fitted; TB finds no stored value). NOT fired in its second
   form: N0 is fixed by (C) with no second number (53.87 +- 0.01 given the content and coupling; the reading of
   the coupling moves it by 1.1 and the index by 0.0008). The sign of b is fixed by stability; the start of the
   stage is an inequality (H0 >= 4.6 M), not a number. So by the stored rule the route counts through n_s, r
   and the running, with the amplitude spent on b.
K7 (standard physics). FIRED, as expected. Every clause is the literature's; the stored theorems used are the
   stored equation and the stored criterion's form (E) and index 3 - 2 nu. Transport-absent in every clause.
   The transport principle adds nothing here.
K3, K6: TB's. From my side only: the rates and temperatures are for one tower's content, with the proviso
   stated in entity 2's Reading; the stage's density scale (3 Mbar^2 H^2)^(1/4) is 2.4e16 GeV at the exit of the
   pivot, above the stored ceiling 6e14 GeV, while H itself (1.35e14 GeV) and M (3.2e13 GeV) are below it.

## Unexpected links

1. The stage sits in the stored red-tilt ledger's form (E) only locally, with (f, kappa, P) = (-3 - 2/N0, 0, 0):
   it is red through the friction excess (the kinetic weight a^3 Q of the mode), with kappa = 0. Every red or
   near-red stored row is red through kappa or a field weight. The stored three-sigma window of the criterion
   translates to 41.93 <= N0 <= 88.88.
2. The share of the anomaly term at the exit of the pivot is an exact rational multiple of the amplitude:
   x = (127/45) A_s/N0 (16 pi^2 alpha = 1016/360). Arithmetic, not structure; recorded so it is not rediscovered.
3. The derived "holds given" of both new entities lists 26 postulates (the field-space premise, (C_loc), the
   single frozen point, Hypothesis (U), ... ), inherited through the stored trace-anomaly result's pins (its
   ceiling and attachment premises), not used by any step here. If TB's audit leads to `contradicts` links
   between the stage and one of them, the build would flag the new entities (E307) for a dependence that is
   only inherited.
4. The stored (UE) row for a white thermal deposit reaches A_s at 3.6e9 GeV; T_r = 7.0e9 GeV is above it
   (more than ten times A_s on that row). Under the stage the slice is of uniform expansion but the contrast is
   not white, so the row does not obviously apply; nobody has examined whether the decay plasma has a white
   term on that slice.
5. Before H = Gamma the plasma is hotter than T_r (T = T_r (4/(15 Gamma t))^(1/4)): any stored use of "the
   reheating temperature" as the largest temperature the plasma ever had fails for a slow decay. This bears on
   Premise (R)'s purpose in every reading, and on the stored ceiling arguments.
6. The equation is a damped oscillator in w with w^2 = H. No connection to the radical normal of the tame wall
   is claimed; noted only so the resemblance of "square root" is not mistaken for one.
7. Two counts of "the content" (TB's link): my n = 8 and g = 116 follow the stored trace-anomaly result; with
   the count (4, 45, 12), g = 106.75 the numbers are N0 = 53.77, T_r = 5.1e9 GeV, still 7 times the cap.

## Proposed text for the open-problem record

(for op.descent-state-and-spectrum, "known"; to be merged with TB's paragraph, which covers the premises and the
towers)
"Results of 20 December: the curvature-squared stage in the stored equation, costed. Given hypotheses (A) and
(E) of the stored trace-anomaly equation, its free coefficient $b$ has one sign for which the flat field is
stable, $b < 0$, and for that sign the equation has a stage of slowly decreasing Hubble rate,
$\dot H = -M^{2}/6$ within explicit bounds, $M = \bar M_{P}/\sqrt{|b|}$, with $3(H_{0}^{2} - H_{1}^{2})/M^{2}$
e-folds between two Hubble rates; it needs a start at $H = 4.6\,M$ for sixty e-folds and nothing above it, and
it ends by itself in an oscillation of the scalar curvature with the mean expansion of dust (proved, argued for
the oscillating phase; \claimref{synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient}).
This is the stage of Starobinsky (1980), standard physics and transport-absent. Under (A) exactly the stage
does not join a radiation field. Given the literature's spectrum as a named hypothesis (SR), which includes a
state on the scalar direction of the gravitational gauge field that Premise (TT) does not posit, the stored
criterion gives $n_{s} - 1 = -2/N_{0}$, and $r = 12/N_{0}^{2}$, running $-2/N_{0}^{2}$,
$|b| = N_{0}^{2}/(24\pi^{2}A_{s})$. Given the literature's decay rates as a named hypothesis (DR), the stored
content at its stored tree-level coupling $\xi = 0$ ends the stage at $T_{r} = 7.0 \times 10^{9}$ GeV, which
fixes $N_{0} = 53.9$ with no further choice: $|b| = 5.8 \times 10^{9}$ (fitted to the amplitude), $n_{s} =
0.963$, $r = 0.0041$, running $-0.0007$, half a standard deviation from the stored index
(\claimref{synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r}). By the rule
for a match the amplitude is spent on $b$ and the route counts through the index with $r$ and the running as
its further numbers. Its price on this side: $T_{r}$ is nearly ten times the stored cap $7.3 \times 10^{8}$ GeV,
so the stage, Premise (R) with the untuned fit and the doublets' stored coupling cannot all be kept; with
conformally coupled doublets $T_{r}$ is $2$ to $4.5 \times 10^{8}$ GeV, below the cap, but the plasma is far
hotter before the radiation field begins. Outside the store, the index is about $3.3$ standard deviations below
the value reported for the ACT DR6 combination at face value. No mechanism is adopted; the stage is recorded as
the one mechanism the stored equation admits with no added field, with its costs."
Attack item to add: "New (20 December). The perturbed field equation with the free term $b$ in the store's
language, and the status of a state on the scalar direction: decides whether (SR) can be derived or must stay
a hypothesis. It ends if the series' field equation is not imposed with the state-independent stress as a
source (hypothesis (E) dropped), since then there is no stage."

## What the maintainer would change, exactly

(nothing below was done by me; no existing store file was edited)
1. store/open_problems.yaml, op.descent-state-and-spectrum: the paragraph and the attack item above (merged with
   TB's), and the two entity ids added to `entities`.
2. synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall, extraction note: its "Not done: the
   solutions with a nonzero free coefficient b beyond their power-law origins" gets a pointer to entity 1 for
   b < 0 and large |b|; optionally a sentence in clause (iv) that the range b < 0 is the stable sign.
3. synthesis.red-tilt-criterion-on-power-law-stages-and-the-index-ledger-of-the-stored-sources: a note (or a
   ledger row at the next version) that under (SR) the stage is the row (f, kappa, P) = (-3 - 2/N0, 0, 0),
   locally, with N0 fixed at 53.9 by entity 2: the first row inside the window whose one chosen number (b) is
   spent on the amplitude and not on the index.
4. store/references.yaml: De Felice and Tsujikawa 2010 (arXiv:1002.4928); Gorbunov and Panin (arXiv:1009.2448);
   Gorbunov and Tokareva (arXiv:1212.4466); Starobinsky 1980; Mukhanov and Chibisov 1981; Starobinsky 1983;
   Vilenkin 1985; the ACT DR6 papers. Bibliographic data of the last five are from memory and must be checked.
5. Links, if wanted (a decision): a pinned `tests` or `contradicts` from entity 2 to
   neutrino.r-descent-reheats-below-lower-heavy, conditional on (DR) and xi = 0. Not added by me.
6. The derived "holds given" of the two entities (link 3 above): inherited through the stored result's pins.
   If that is unwanted, the cure is in how the stored trace-anomaly result pins its ceiling and attachment
   premises, not in the new entities.
7. Status: I set both entities to `proved` with every clause labelled, following the stored trace-anomaly and
   band-data results (proved, with computed and argued clauses). Entity 2's clause (iii) rests on two
   floating-point constants entered as brackets; if the maintainer reads "proved only with a complete proof"
   strictly, entity 2 should be `conjectured`. Its clause (v) does not depend on those constants.

## Decisions for Leon

1. Which gives, if the stage is kept on record as an option: Premise (R); the cap (the untuned fit and the
   identification of the two papers' scales); the doublets' tree-level coupling xi = 0; or the stage.
   Recommendation: change no premise; record the stage as a costed standard mechanism, not adopted.
2. Hypothesis (A) against the stored coupling of the doublets. (A) counts the doublets as conformally coupled
   (weight 1016) and the store reads them at xi = 0. The stage's join, K1 and K2 all turn on this. Recommendation:
   decide the doublets' curvature coupling as a question of its own (it also moves the stored induced-gravity
   coefficient), not in order to pass K2.
3. (SR) and (DR): keep as named hypotheses (my recommendation, until the PDFs are read by a person or the
   perturbed equation is derived in the store's language), or import as Facts.
4. (SR)(b) posits a state on the scalar direction of the gravitational gauge field, outside Premise (TT) and the
   Decision of 24 November ("and nothing more"). Whether the series would ever posit it is yours; nothing here
   needs the decision now.
5. Whether the ACT DR6 value of the index is imported. At face value the route is 3.3 sigma below it; the paper
   read on it says about 2 sigma. Recommendation: do not import a single number without its covariance.
6. Status of entity 2 (`proved` with labelled clauses, or `conjectured`): see item 7 of the maintainer's list.
7. How K1 is scored: the stage exists and is stable (not fired); the join does not follow from (A) and (E)
   (fired on the letter). TB reaches the same verdict independently.
