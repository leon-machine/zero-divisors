# fixes-KA (fix round, run 2026-12-09-promising)

Entity: synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms
(verify/RK.md section 1: SOUND WITH FIXES, wording only). Every listed fix applied in place; no rebuttal.

1. Proof of (iv): the referee's parity-odd exclusion sentence added verbatim (the epsilon symbol written in LaTeX).
2. Clause (iv) label: "the symmetric colour part of the Dirac triangle by the orientation argument" added.
3. One-liner: "(massless gauge fields, Dirac fields coupled through a vector current)" inserted after
   "the logarithms are".
4. Technical: "a Dirac field coupled through a vector current adds +4/3 per unit index; the identities are those
   of the unbroken directions".
5. Lay: (Sh) named: "provided the loop integrals are defined in a way that respects shifts of the loop momentum,
   as dimensional continuation does".
6. Formal (v): "4/3 per unit index for a Dirac field".
7. Formal Reading headed "Reading (argued): which stored results need which identity."
8. Scope sentence on non-commuting masses: marked "not proved here" and the chiral first-order result (KB's, same
   run) cited by mention, clause (iv); no pin, no claimref.
9. __pycache__/ removed from the entity folder (also after the gate run).
Not changed: check.py, pins, title, status, numbers.
Referee note on my record of the wrong Dirac ordering (-1/3 against the referee's 0 for l1 <-> l2): my wrong order
was a different one (<l2 u_m l1 u_j l u_i>), as the referee supposed; immaterial.
Bridges: findings/bridges.md addresses no link to this entity ("self-energy has no hit"); nothing to do.
Gate: flock /tmp/gate-0.lock python3 colony/runcheck.py <folder>/check.py: 5 of 5 PASS.

check4: pending (orchestrator)
