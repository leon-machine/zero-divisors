# Bridges, run 2026-11-30-einstein-routes

Bridge pass by XB after the attack round's midpoint, from attack-PA.md, attack-FA.md, attack-LA.md and the four
draft entities. Each link was tested by direct lookup or by a short exact computation (scripts in work/XB/);
none is a long derivation. Labels: computed / argued. Leads sent are also at the top of attack-XB.md.

## Links kept

B1. Routes 1 and 3: the pole at null momentum carries the whole first-order source clause. (computed identity,
argued use; sent to PA and LA as M1)
On sources conserved at a null momentum k, (1/2) sum over the two free directions of <T1, e><e, T2> equals
<T1, T2> - (1/2) tr T1 tr T2, exactly (work/XB/pole.py: 36 pairs of sources at each of three null momenta).
PA: path independence with one generator puts the matter's whole momentum density in the constraint and is
blind to a scalar coupled to the trace. LA: every finite-order member with a(0) = 1 has Einstein's pole. Put
together: the first-order clauses reduce, at long range, to "the two free directions are the only states at
null momentum that conserved sources exchange". A scalar without a mass is a seventh kernel direction at null
momentum (entity synthesis.first-order-field-with-one-scalar-mixing-in-two-frames, clause (ii)) and adds
beta tr T1 tr T2 to the residue. Entities: PA's path-independence entity and LA's low-energy entity.

B2. Routes 2 and 3 and the frame: the fourth-order directions are contact terms between stresses. (argued;
for the scalar direction proved in the entity; sent to FA as M2)
FA: eps(I, V, F, F) = Y(F, F) + tr(Ric0^2) on torsion-free curvatures, and the two fourth-order directions are
tr(Ric0^2) and the scalar square. LA: at first order there are exactly two fourth-order operators, and every
departure from Einstein's exchange is regular at Q(p) = 0. On shell Ric0 is the trace-free stress, so to first
order in its coefficient each fourth-order density is a contact coupling of the matter's stress with itself
and nothing in vacuum (the standard removal by a redefinition of the field, from memory). For the scalar
direction the statement is exact at first order: the stored model C form is a scalar coupled to the trace in
another frame (entity clauses (iii), (v)). Consequence: at first order the derivative clause is not
distinguishable from a statement about the matter's contact couplings; the first departure that no change of
frame removes is the stored model D, at second order. Entities: FA's quadratic-invariants entity, LA's entity.

B3. Routes 2 and 3: the stored hypothesis (P) is not kept by the stored matter. (lookup; sent as M3)
The Maxwell and scalar densities need the frame itself, which (P) forbids; and, given LA's hypothesis (L), the
matter's logarithms add the Weyl square with slope 37/(480 pi^2) to the gravitational functional. So "no
inverse frame, no further field" can hold for the density at one scale at most.

B4. The open datum xi_R across three results. (computed from the entities; sent as M4)
B = 8(1 - 6 xi_R) (stored), the R^2 slope (1 - 6 xi_R)^2/(288 pi^2) (LA), the tree mixing c = xi_R v (XB).
The first two vanish at 1/6, the third at 0. No value makes the scalar direction of the derivative clause
exact in the frame of the stored definition, given (L).

B5. One premise under all three routes. (lookup)
(T) of the stored inverse-frame-free result ("built from the pair and no further field"), completeness of
(CAN) on route 1 (PA: "the pair as the sole gravitational variables"), and "no further state without a mass"
on route 3 are one clause, the "and of nothing else" of (Q'). None of the three principles supplies it.

B6. PA's item 4 and the earlier run's lead L2 (next order of closure). (lookup)
PA fixes the four cubic terms h pi pi by path independence on the momentum and retests the ten coefficients of
the stored potential. The stored attack item on the next order is thereby narrowed, not closed.

## Links rejected

R1. Frozen point plus path independence gives more than either. Rejected by lookup: FA's fourth-order
densities are invariant under the displacement gauge, so they pass path independence with one generator once
their further canonical variables are admitted; route 1 excludes them only through completeness of (CAN),
which is (T) again (B5). The two principles together give what each gives.
R2. The low-energy reading removes a hypothesis of the closure result. Rejected by lookup: the closure result
already proves that squares of the first-order curvature drop out of every bracket at its order, so the
derivative part of (LOC2) is idle there with or without route 3; at the next order it is not, and route 3 says
nothing exact about that order.
R3. Unimodular gravity as a counter-model to route 1 or to the source clause. Rejected: with a conserved source
it is the stored conclusion with the constant free (XB3 did not fire); it shows only that the trace part of the
source clause follows from the trace-free part with conservation, which is stored.
R4. The Henneaux-Teitelboim pair as a second gravitational variable that defeats route 1. Rejected: it changes
no equation; PA's statement of "sole variables" has been worded to allow it.
R5. The stored rung field as a counter-model to the low-energy reading. Rejected: every stored scalar has a
mass, and the mixing dies below the shell (XB6 fired; LA clause (vi) agrees).

## Leads left for later runs (untested)
L1. Hojman, Kuchar and Teitelboim's kinematic condition (the normal generator moves the induced metric
ultralocally) as the source of the bound on derivatives on route 1, at the next order of closure in the
store's variables. Needs the 1976 paper read.
L2. The pole clause as the record's invariant form of the two clauses at first order, with (T0) as a premise.
L3. The case z f0 + 6 c^2 = 0 of the mixed system (the conformal value: the scalar is a gauge of scale) against
the stored scale tractor and almost-Einstein reading of the frozen point.
