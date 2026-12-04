# Fixes, HA (referee RH items 1 and 2; bridges L1, L2)

## synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit (RH 1, SOUND WITH FIXES)
- Unit of the massive field: Setting's last sentence replaced verbatim by RH's text (one-particle unit is that of
  (HS); every map here is a left multiplication or displacement; for m_0 > 0 I_4 reverses the sign of m_0, the unit
  is right I sigma_3; at m_0 = 0 left I_4 also). (i): parenthetical replaced verbatim ("complex Hilbert space";
  unit on the right). (ii): "isometry, linear over the unit of the field". Proof (i), (ii) adjusted to match.
  Proof (vii): charge phase psi -> psi e^{I sigma_3 theta}, I_4 phase only at m_0 = 0 (verbatim).
- Clause (v) restricted verbatim ("provided T there extends to a C^1 field up to x_0 (as in (vi), where T is the
  identity)"); proof of (v) says why the static case qualifies (T = identity by (vi), rapidity unbounded);
  Consequence (formal and proof): "with (v) in the case of (vi)".
- "future-pointing" added to the physical tangent k in the Setting.
- Note: decision (3) for Leon added, the store-wide unit of the massive even Dirac field (RH decision 1).
- Weak spot (displacement check, identity at x_0 a tautology): acknowledged, not changed; the referee notes nothing
  is lost, and the clause is a one-line consequence of Definition (e). The pinned instance added in the attack
  round carries the check's content.

## synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge (RH 2, SOUND WITH FIXES)
- (iii) parenthetical replaced verbatim (left e^{I_4 theta/2}; helicity phase relative to the right unit, not a
  scalar); proof (iii)'s description of the check worded to match.
- Technical: vacuity sentence added verbatim at its end.
- One-liner: "KMS at 8 pi M on the exterior half of the horizon" (verbatim); also "(finitely many channels)" on
  the collapse phrase.
- Lay: both replacements verbatim.
- (Had-K): "gauge-invariant (for the charge phase of the field, ... Setting and (vii))".
- (vi) overlap (RH section 3, bridges L2): kept as the finite-channel assembly (it is correct) and now cites
  synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field by mention (no pin,
  sibling not yet accepted) as superseding it for all channels and a named smooth field. If the maintainer prefers,
  (vi) can be dropped once HB's entity, with (G) removed, is accepted.
- Bridges L1: nothing to change in my entities; the wording corrections are for WB. L2: consistent with the above.

## Runs (lock 0, runcheck only)
gauge-covariance 6/6 PASS; eternal hole 5/5 PASS. Checks unchanged in this round.

check4: pending (orchestrator)
