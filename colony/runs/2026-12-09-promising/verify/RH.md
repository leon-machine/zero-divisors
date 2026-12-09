# Referee RH (gate lock 0): the horizon state

Blind: findings/ and work/ not read. Read: REFEREE.md, colony/BRIEF.md (referee), RUN.md (Imports, Filing, Language,
Standards), store/conventions.md (Where the unit stands), the three entities in full, the formal statements of the
pinned Kruskal-gauge theorem, the (H_E) premise v3, the scaling-limit theorem v8 (scope of (b)), the gauge-covariance
theorem (iv), the univalence theorem, the scoped univalence premise, and the two-units entity (formal).
My scripts: verify/RH/own_dw.py, verify/RH/own_ds.py; perturbed checks: verify/RH/{dw_p1,dw_p2,ds_p1,ds_p2}/check.py.

| entity | verdict |
|---|---|
| synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-null-vacuum-on-both-horizons | SOUND WITH FIXES |
| synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state | SOUND WITH FIXES |
| synthesis.imported-hartle-hawking-israel-state-of-the-klein-gordon-field-is-hadamard | SOUND WITH FIXES (one word) |

Gates: `tp.checkone` 5/5 pass on each derived entity; `tp.lint` 0 errors, 0 warnings on all three; no em dashes.
Past cone: both derived entities carry the four foundation postulates (continuum-completion, minimal
non-commutativity, superposition over the integers, the bit), inherited through the pinned Kruskal-gauge theorem
and the univalence theorem (same cone as those predecessors); none is used in the proofs; no postulate is pinned
and no assumes edge is added. The ledger line "transport-absent" is accurate for both.

## 1. Double-wedge state (Kruskal field)

### Proof steps
(i) Reflection: checked by hand that sigma a sigma reverses e_t, e_rho and fixes angular vectors, sigma^2 = 1,
sigma sigma~ = -1; the label differential and the displayed identity hold; the covariance D(S psi) = S D psi uses
S^{-1} only, so S = sigma (even, not a rotor) keeps the mass (left I_4 reverses it, as the check contrasts). The
current goes to -sigma J sigma: density J.e_t kept, so W is isometric on solutions although the reflection reverses
time orientation; W commutes with u_t (f_t linear, U_t commutes with sigma). Correct.
(ii) Wedge splitting: the Dirac one-particle space is L^2 data, S is null in Sigma; invariance of K_+ by causal
support. Correct (global hyperbolicity of r > 0 cited from memory, flagged).
(iii) Projection identities recomputed by hand and in exact arithmetic. Correct. Purity via a projection symbol, KMS
of the wedge restrictions via the I-state theorem. Correct.
(iv) Recomputed independently: the boost generator on phi^+_w = u^{-1/2+Iw} is -kappa w (from the smeared action
b_t F(V) = e^{-kappa t/2} F(e^{-kappa t} V)), so c_beta -> (1 + e^{-2 pi x w})^{-1}; the null vacuum kernel
(I/2pi)(u - v + I0)^{-1} and its cross block I (2 cosh pi w)^{-1} (Euler); the Hardy vector (1, -I e^{-pi w}).
k sigma = -k, k' sigma = +k' recomputed. On N the (future, past) entry is -z s_x for a cross block s z W; on N' it is
conj(z) s_x (the block is the adjoint one and the fibre sign is opposite): both equal I s iff z = -I, i.e. eps = +1.
The claimed cancellation is right.
(v), (vi): follow, given the pinned clause (v) of the Kruskal-gauge theorem.

### Point (1): the family is larger than the sign eps
Yes. Every gauge-invariant quasi-free state whose symbol is a projection with the K_+ block c_beta and the K_- block
1 - W c_beta W has cross block (K_- -> K_+) equal to s_beta Y W with Y any unitary on K_+, linear over the right unit,
commuting with h_+ (polar decomposition: X X* = s^2 and X* X = W s^2 W force X = s V with V unitary; the off-diagonal
block of C^2 = C forces V = Y W with Y c_beta = c_beta Y). All such states are pure and Killing-stationary
automatically. eps = +-1 is the two-point subfamily Y = -eps I. The family contains the whole circle Y = e^{I theta}
and every unitary of the commutant (a different phase per channel or per spectral value). Computed (own_dw.py, A):
the symbol is a projection for every unit z; restricted to N and N' it is the null vacuum only for z = -I and
period ratio 1, so within the circle the uniqueness survives. Computed (own_dw.py, B): with two channels in K_+, one
in the range of j_+ and one orthogonal to it, Y = diag(-I, z2) gives the null vacuum on N for every z2.
So: the restriction to N fixes beta and fixes Y = -I only on the range of j_+; both horizons fix Y on the closed
span of ran j_+ and ran j'_+. Whether that span is K_+ (a scattering/completeness question, not stored) is not
shown. The uniqueness clause of (iv) ("each of the two equalities alone already forces both values") and clause
(vi) ("a double-wedge state with (Had-K) exists iff omega_* has (Had-K)") are true only for the eps family as
defined; they are not stated against the full family. The lay text overclaims ("all the other candidates are
ruled out").
Also: eps = +1 is relative to the choice sigma = e_rho e_t; -sigma is an equally valid lift (W -> -W), which swaps
the two signs (perturbation dw_p1 shows the check is tied to that choice). The state omega_* is independent of it.

### Unit
The cross block uses I = right I sigma_3: the right unit for m_0 > 0, correct, and W (a left multiplication)
commutes with it. But the sentence "the carriers ... whose unit, written I_4 in the stored theorems, is I carried by
the trace" (formal preamble; also in the extraction note) is false as an identification: on the fibre E_k left I_4
and right I sigma_3 agree on a 2-dimensional half and are opposite on the other (computed, own_dw.py C:
dim{L = R} = 2, dim{L = -R} = 2; two-units entity (i); the pinned Kruskal theorem (iii) says the same). The
conclusion survives because the null vacuum is one state for either unit (two-units entity (iv)) and the 1-symbol
A_0 (x) id commutes with Gamma (two-units (v)); the entity needs that result and does not pin it.

### Point (2): carrier clauses, not (Had-K)
Said at formal, technical, one-liner and lay levels: "uses no Hadamard condition", "(HHI-D) ... not shown", "that it
is Hadamard there is not shown"; (HHI-D) is named as a displayed hypothesis, not implied. One label is stronger
than its text: the heading of clause (v), "Premise (H_E) is realised by a state of the bulk field". Since (H_E) v3
the premise's content for the eternal hole is (Had-K) with (Stat) (its clause (1)); (H0) to (H3) are its carrier
clauses, now consequences. The body of (v) correctly says "every carrier clause".

### Check
Perturbations: dw_p1 (sigma -> e_t e_rho) fails 3 of 5; dw_p2 (null vacuum cross block conjugated) fails the
horizon check. Weakness: in check_restriction_to_both_horizons_... the matrices onN and onNp are written by hand
(onNp with the sign and the 1 - (1 - c) entered directly), not obtained by compressing C with j and j'; the
claimed cancellation of the two reversals is therefore encoded, not computed. own_dw.py (A) shows how to compute it
from explicit horizon maps.

### Fixes (exact)
1. Formal (iii), append: "These are not all such states: for every unitary Y on $\mathfrak{K}_{+}$ commuting with
   $h_{+}$ and with $\mathcal{I}$, replacing $-\epsilon\,\mathcal{I}$ by $Y$ (and $\epsilon\,\mathcal{I}$ by $Y^{*}$)
   gives a self-adjoint projection commuting with $u_{t}$ with the same blocks on the two wedges, and every
   gauge-invariant quasi-free pure state with these wedge restrictions is of this form; the double-wedge states are
   the subfamily $Y = -\epsilon\,\mathcal{I}$."
2. Formal (iv), after "each of the two equalities alone already forces both values", add: "within the double-wedge
   states. In the family of (iii), $\omega\circ\psi_{N} = \omega_{0}$ forces $\beta = 8\pi M$ and $Y = -\mathcal{I}$ on the
   range of $j$ restricted to $V > 0$ only, and the two equalities together force $Y = -\mathcal{I}$ on the closed span
   of the ranges of $j_{+}$ and $j'_{+}$; whether that span is $\mathfrak{K}_{+}$ is not shown."
3. Formal (vi), first sentence after "Hence": "among the double-wedge states, one with (Had-K) exists if and only if
   $\omega_{*}$ has (Had-K)"; and add to "What is not obtained" a (4): "Whether a state of the family of (iii) with
   $Y \ne -\mathcal{I}$ off the horizon modes can satisfy (Had-K)."
4. Heading of (v): "(The carrier clauses of Premise (H$_{E}$) hold for the restriction of a state of the bulk field;
   proved.)"
5. Unit sentence (formal preamble and extraction note): replace "whose unit, written $I_{4}$ in the stored theorems,
   is $\mathcal{I}$ carried by the trace" with "read here with the unit $\mathcal{I}$; on the fibre left $I_{4}$ and
   right $I\sigma_{3}$ agree on one half and are opposite on the other, and the null vacuum is the same state for
   either unit (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}
   (i), (iv), (v))", and pin that theorem @1 with premise() in the horizon check.
6. Say once that the sign $\epsilon$ is relative to $\sigma = e_{\rho}e_{t}$ (the lift by $-\sigma$ exchanges the signs).
7. Lay: "all the other candidates are ruled out" -> "the other states built this way are ruled out; states paired
   with a different phase away from the horizon are not".
8. Check: compute the horizon blocks as $j^{*}Cj$, $j'^{*}Cj'$ from explicit maps (and optionally scan a rational unit
   z), instead of entering onN, onNp by hand.
9. "What is not obtained" (1): cite \claimref{synthesis.imported-hartle-hawking-israel-state-of-the-klein-gordon-field-is-hadamard}
   for the scalar theorem.

## 2. De Sitter static patch

### Point (3)
Dilation gauge: hb^{-1}(a) = a/sigma, sigma Lorentz invariant, so the boost about the origin is a symmetry with a
constant rotor; recomputed. On N, sigma is constant along generators, so lambda = s/sigma is affine (any constant
multiple of s is) with physical tangent n; f_t multiplies lambda by e^{Ht}; U~_t acts on E_n by e^{Ht/2}: the static
flow is the carrier boost with kappa = H exactly. Killing norm H rho/sigma <= 1 with equality at H rho = 2; I checked
independently (own_ds.py) that with r = (1 - u)/(H(1 + u)), u = H^2 rho^2/4, the norm is sqrt(1 - H^2 r^2) and
d rho/sigma = dr/sqrt(1 - H^2 r^2): t is the standard static time, normalised on the geodesic r = 0, so kappa = H and
the temperature H/2pi are right.
Isometric flux trace "for every state, any mass": correct, because the anticommutator clause (b) of the scaling-limit
theorem v8 is stated for every m_0 >= 0 on any small piece of a null hypersurface and is a property of the field
algebra, carried to all profiles by the dilation and continuity. Minor: (b) sits inside a theorem whose setting
names a Hadamard state; say that the anticommutator part is state-independent.
Existence for m_0 > 0: stated as conditional at formal (vii), "What is not obtained (3)", extraction note; the
one-liner and lay say existence only at mass zero. Correct; the spinor Bunch-Davies state is cited, not imported.
Massless existence: conformal weight 3/2, D psi = sigma^{5/2} grad chi, rotor invariance of the flat vacuum and the
restriction bookkeeping recomputed; correct.
What remains of the scoped univalence premise: clause (a), for the modes of a Dirac field on the de Sitter field,
is implied by (W_Lambda) together with flow invariance (or a static-time mean); clause (b) untouched; the mirror
tower part is argued only (its field not constructed). This matches the premise's own "Why these are not covered".

### Unit
"its unit is that of the pinned scaling-limit theorem" names I_4 (theorem v8 writes W_0 with I_4). For m_0 > 0 the
restricted state's form W_0 (x) id + bounded is a statement with the right unit I sigma_3 on V_Lambda (two-units
entity, Consequence). Conclusions naming only the state (omega_N = omega_0, KMS of the half) survive.

### Check
Perturbations: ds_p1 (fibre weight e^{Ht} for e^{Ht/2}) and ds_p2 (lambda = s/sigma^2) each fail the horizon check.
Weaknesses: `beta_H_over_pi = F(2); ok = ok and beta_H_over_pi == 2` is a tautology; premise(HS_ID) and
premise(RESTRICT_ID) are called in a function that uses neither.

### Fixes (exact)
1. Replace "its unit is that of the pinned scaling-limit theorem" with "for $m_{0} > 0$ its symbols are read with the
   right unit $I\sigma_{3}$ on $E_{n}$, and for $m_{0} = 0$ either unit; the null vacuum is the same state for both
   (Theorem \claimref{synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share}(iv))"; pin @1.
2. Title (the text proves (P) on the generators and reduces it on the boundary modes to (W_Lambda)): "Carrier clauses
   of (H$_{E}$) and (P) on the generators of the de Sitter static patch" (or keep, if the maintainer prefers; the
   one-liner is accurate).
3. (iv), add: "The anticommutation relation of clause (b) of that theorem does not depend on the state."
4. Check: delete the beta_H_over_pi lines; move premise(HS_ID), premise(RESTRICT_ID) into a function that uses them
   or drop them.

## 3. Imported HHI state (Gerard, arXiv:1608.06739)
Opened myself (abstract page and full text through a fetch, 9 Dec 2026). Confirmed: Theorem 7.5 (lambda^+ = q o
D_ext, lambda^- = lambda^+ - q; quasi-free state on M; pure, Hadamard, the unique extension of the double beta-KMS
state with the continuity property); Proposition 7.4 ("There exists at most one quasi-free state omega for the
Klein-Gordon field on M such that" its restriction to M^+ u M^- is omega_beta and its covariances map C_c^infty(M)
into C^infty(M)); Subsect. 2.1 (globally hyperbolic, complete Killing V, B = {V = 0} compact orientable codimension
two, assumed connected, Sigma containing B with V orthogonal to it); 2.2 (wedge reflection); 2.4 (m >= m_0^2 > 0,
"we consider only massive fields", stronger than Sanders' m > 0); beta = 2 pi/kappa from smoothness of the rotated
metric (Sect. 7); invariance under V only in the introduction; the word "Dirac" does not occur. Sanders arXiv:1310.5537:
scalar field, DOI 10.1007/s11005-015-0745-2 matches. The GA restatement does not strengthen the source except in (c):
it drops "quasi-free".
Fix: (c) "it is the only quasi-free extension of the double $\beta$-KMS state to $M$ whose spacetime covariances map
compactly supported smooth functions continuously into smooth functions". Optional: the source needs the reflection
only on the two wedges and a neighbourhood of B (stored hypothesis is stronger, so the Fact is weaker: acceptable);
the source's field is the charged one, Fact (a) of the microlocal condition is the neutral one (Subsect. 3.1.2
relates them).

## Duplicates and contradictions
None contradict. The import is the scalar counterpart of (HHI-D) and is cited but not pinned (fine). The de Sitter
entity's existence at m_0 = 0 versus the open (HHI-D) for the eternal hole is consistent and both say so.
The double-wedge (vi) uniqueness and the import's (c) uniqueness are different statements (eps family versus
smoothing covariances); fix 1-3 makes that visible.

## Point (4): pins another part of the run may raise (noted only)
double-wedge: r-on-the-eternal-hole@1, imported-dimock@3. de Sitter: r-on-the-eternal-hole@1,
hadamard-scaling-limit-premise@8 (its W_0 is written with I_4: the unit item above), bulk-hadamard-states-restrict@5,
imported-dimock@3. All are the current versions today; re-pin if the unit audit raises them.
