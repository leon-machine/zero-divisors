# Attack "filling" (angle A, constructive), target T3: position as filling fraction

Run 2026-12-21-price. Agent: Claude Opus 5.5. Status: routes and kill condition registered before any computation (sections above Results unchanged since). Verdict: DEAD, K5 fired. No proposal filed.

## Orientation (read in full)
- synthesis.boost-stationary-incidence-vacua-read-interval v2 (proved, ledger essential by the build; its own note says transport-convenient): on L_x the occupation of lambda1 Omega_x + mu Psi_x is (A u^2 + B v^2)/(A(1+u^2) + B(1+v^2)), A = |lambda1|^2, B = |mu|^2; boost-constant sections have Boltzmann factor |Q(x)| = |uv|, attained by A|u| = B|v|.
- synthesis.incidence-vacua-thermofield-real-capacity v6: Omega_x, Psi_x are thermofield doubles with Boltzmann factors u^2, v^2 (u, v != 0); occupation segment [f(u^2), f(v^2)], f(s) = s/(1+s).
- one-relation.spacetime-manifold-vacuum-lines v6, one-relation.third-constant-conversion-constant-between-charts (ledger absent; Witt rescaling f_+ -> lambda f_+ is the boost, rapidity log lambda).
- Outside source, prices.tex, subsection "Relocating one tensor index" and Lemma "One index" (read for the mathematics only). Correction to the run's summary: in the Lemma the position u in [0,1] is GIVEN (d(A,C) = u d(A,B)); the exterior degree b is chosen so that R_+/R = binom(Q,b+1)/binom(Q,b) = (Q-b)/(b+1) = Q^(s+o(1)), where s = t^(-1) log_q(F(T_A)/F(T_B)) is set by the endpoint prices, not by the position. So the parameter fixed by the neighbouring-dimension ratio is s (a log-slope), and u enters only as the exponent weight in the log-linear interpolation F(T_C) <= F(T_A)^(1-u) F(T_B)^u. Their identity D_j L_i + L_i D_j = delta_ij on the exterior algebra of k^Q is the CAR on the Fock module of Q modes (our Lambda W); that part is common ground and not new.

## Routes
R1 (problem's own; level ratio of a product Gibbs state). Put Q copies of our one ascent mode, each in the Gibbs state with Boltzmann factor z (z = u^2 for Omega_x). The level-b weight on Lambda^b k^Q is p_b = binom(Q,b) z^b/(1+z)^Q, so p_{b+1}/p_b = z * R_+/R exactly. At the modal level the dimension ratio is pinned to 1/z. Delivers: an exact statement of where their s and our Boltzmann factor meet (s ~ -log_Q z) and whether the meeting is Q-independent. Needs: only binomials and the CAR. Fails if: the identification needs log_Q (Q-dependent) or Q -> infinity.
R2 (from the outside Lemma's log-linear interpolation). Compare F(T_C) <= F(T_A)^(1-u) F(T_B)^u with geometric interpolation of the two spanning Boltzmann factors u^2, v^2 along L_x; ask whether the mixing weight on L_x that realises (u^2)^(1-theta) (v^2)^theta is theta (an identity "position = mixing fraction"). Delivers: a one-mode, Q-free comparison. Fails if: the mixing weight is not theta (then the log-linear interpolation is a reparametrisation, not an identity).
R3 (own; rapidity). Along a boost orbit log(u_lambda^2) = log(u^2) + 2 lambda is linear in rapidity, as their s is linear in log of the dimension ratio. Delivers: a reading of "position" as rapidity. Fails if: matching it to s again needs the base Q (log_Q), so the scale is Q-dependent.
R4 (own; Q = 1 exterior algebra). Their construction at Q = 1 is exactly our one mode; check what their dimension ratio is there. Fails trivially if the ratio is constant (then the Boltzmann factor is invisible to it).

## Choice
R1, with R2 and R4 as side computations (small, same script). Reason: R1 is the only route where their parameter and ours appear in one exact identity; R2 and R4 test the two ways it could be Q-free.

## Kill condition (registered before computing; sharpens K5, does not weaken it)
K5 fires if EITHER
 (a) for a fixed z in (0, infinity) (a fixed null coordinate u != 0), the dimension ratio R_+/R at the modal level b*(Q,z) of the Q-mode product Gibbs state is pinned within a window around 1/z whose log_Q tends to 0, so s(Q, z) -> 0 as Q -> infinity for every fixed u (one mode cannot carry a nonzero s); OR
 (b) no function g exists with R_+/R(Q, b*(Q,z)) = Q^(g(z)) for all Q >= 2, tested exactly by comparing (R_+/R at Q = 4)^1 with (R_+/R at Q = 2)^2 (and Q = 9 against Q = 3) at rational z, AND R2 shows the mixing weight realising theta on L_x is not theta.
A positive result requires an exact Q-independent identity, checked for Q = 1..6 in rationals.

## Results (script work/filling/filling.py, exact Fractions with GA.py, 14 checks, all PASS, about 2 s)

1. (computed, common ground, transport-absent) Their identity D_j L_i + L_i D_j = delta_ij on Lambda k^Q is the CAR of our Fock module, checked on every basis state for Q = 1..4. Not new on either side.

2. (proved, elementary; computed Q = 1..6 by summing basis states; transport-absent) Exact Q-free identity. Give each of Q modes the Gibbs state with Boltzmann factor z (one copy is the ascent marginal of Omega_x when z = u^2). The weight of exterior degree b is p_b = binom(Q,b) z^b/(1+z)^Q, and
       p_{b+1}/p_b = z * (Q-b)/(b+1) = z * R_+/R   for every Q >= 1, 0 <= b < Q.
   This is where their parameter and ours meet: the odds between neighbouring levels is the PRODUCT of our Boltzmann factor (a weight) and their dimension ratio (a count). They are two factors of one number, not the same factor.

3. (computed) At Q = 1, b = 0 their ratio R_+/R is 1: on one mode their split parameter is identically zero and the whole odds is our Boltzmann factor. One mode carries no information in their parameter.

4. (proved: the mode conditions p_{b-1} <= p_b >= p_{b+1}; computed Q = 2..59, five z; mode certified by enumeration for Q < 12) At the modal level b* of the Q-mode Gibbs state,
       b*/(Q-b*+1) <= z <= (b*+1)/(Q-b*),   i.e.  R_-/R <= z <= R/R_+.
   So at the mode their exponent s = log_Q(R_+/R) satisfies s = -log_Q z + O(log_Q of a window that tends to 1), that is s ~ beta/ln Q with e^(-beta) = z. Our Boltzmann factor u^2 corresponds to s ~ -2 log_Q|u|: the base of the logarithm is the number of modes.

5. (computed) For fixed z = 1/4: R_+/R at the mode is 80/21, 8000/2001, 80000000/20000001 at Q = 10^2, 10^4, 10^8 (it tends to 1/z = 4), and |s| <= 1/2, 1/4, 1/8 respectively. For every fixed u != 0, s -> 0 as Q -> infinity. A nonzero s needs z = Q^(-s+o(1)), a Boltzmann factor that depends on Q (checked: z = Q^(-1/2) at Q = 4, 9, 16, 100 sits at the mode with R_+/R near Q^(1/2)).

6. (computed) No Q-free exponent: for each of z = 1/4, 1/2, 1, 3, 9/7, (R_+/R at Q=2)^2 != R_+/R at Q=4 and (R_+/R at Q=3)^2 != R_+/R at Q=9, so there is no g with R_+/R(Q, b*(Q,z)) = Q^(g(z)).

7. (computed; restates stored content, transport-convenient) R2 on the incidence line, Fock module of a, b, c: the ascent odds of lambda1 Omega_x + mu Psi_x is the convex mixture (A u^2 + B v^2)/(A + B) (12 cases, including the two spanning vacua). The boost-stationary weights A|u| = B|v| give odds |uv| = sqrt(u^2 v^2), the geometric midpoint (theta = 1/2) of the two spanning Boltzmann factors, at every point. This is the stored clause (iii)-(iv) of synthesis.boost-stationary-incidence-vacua-read-interval read as a geometric mean; it is not new. The log-linear position theta is NOT the mixing fraction: at u = 1/2, v = 8 (theta = 1/2) the weight B/(A+B) is 1/17 and the Psi-sector probability is 13/17; at u^2 = 1, v^2 = 8, theta = 1/3 (odds 2) they are 1/7 and 3/7. So "position along the segment" in the sense of their Lemma (the exponent u in F_A^(1-u) F_B^u) corresponds on L_x to log-linear interpolation of Boltzmann factors, which is a reparametrisation of the mixing weight, not an identity with it, and the only distinguished point (boost-stationary) is the midpoint.

8. (argued) R3 (rapidity): along a boost orbit log(u_lambda^2) = log(u^2) + 2 lambda, linear in rapidity, so -log_Q(u_lambda^2) is linear in lambda with slope -2/ln Q: again the scale is set by ln Q. Nothing Q-free.

## Verdict for T3: DEAD. K5 fired (both (a) and (b) of the registered condition).
Exact statement obtained: on Lambda k^Q with Q modes each of Boltzmann factor z, the neighbouring-level odds is z * R_+/R exactly for every Q; at the modal level R_-/R <= z <= R/R_+, so their split exponent s = log_Q(R_+/R) equals -log_Q z up to a window that closes as Q grows. Hence: (i) the meeting is through log_Q, a Q-dependent reparametrisation (s ~ beta/ln Q); (ii) for any fixed null coordinate u != 0 the corresponding s tends to 0; (iii) on one mode (Q = 1) their ratio is 1 and carries nothing. Their parameter is a count (entropy of a level of many modes, asymptotic in Q); ours is a weight on one mode (Schmidt ratio of a thermofield double). They agree only in the trivial sense that both enter one product (item 2), which is the textbook binomial level ratio of a product Gibbs state. The "linear in a logarithm of odds against quadratic in the coordinate" difference is real: s is linear in log z, z = u^2 is quadratic in u, and the two are linked only through log_Q.
Also recorded: their "position" u is not set by the dimension ratio; it is a free exponent weight, and its only analogue on L_x (log-linear interpolation of u^2, v^2) is not the mixing fraction (item 7).

Ledger: items 1 to 6 transport-absent (fermionic Fock combinatorics); item 7 transport-convenient (conformal model and Fock module, already stored).

Proposal: none. Items 2 to 6 are textbook (binomial mode of a product Gibbs state) and transport-absent; item 7 is contained in the stored claim. A dead idea is recorded here with its computation.

## Unexpected links
- (argued) The boost-stationary marginal |Q(x)| is the geometric mean of the two spanning Boltzmann factors u^2 and v^2, and their Lemma's log-linear interpolation has its own midpoint at u = 1/2. The resemblance is of formulas (a geometric mean appears in both) and is not an identity: on their side the midpoint is one of a continuum of positions, on ours it is singled out by boost-constancy. Not pursued further.

## Decisions for Leon
None required. (If Leon wants the elementary identity of item 2 in the store as a remark tying the exterior-degree ratio to Boltzmann odds, it would be a note, transport-absent; this attack does not recommend it.)
