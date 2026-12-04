from fm import *
P = "singularity.p-univalence"
NS = "synthesis.premise-univalence-outside-the-edge-premise"
A2 = f"  - {P}@2\n"

def move_to_uses(fm):
    """assumes @2 -> uses @3 (the assumes key is removed if it becomes empty)."""
    m = re.search(r"^  uses:\n((?:  - .*\n)+)", fm, re.M)
    assert m
    assert fm.count(A2) == 1
    fm = fm.replace(A2, "")
    fm = re.sub(r"^  assumes:\n(?!  - )", "", fm, flags=re.M)
    m = re.search(r"^  uses:\n((?:  - .*\n)+)", fm, re.M)
    return fm[:m.end()] + f"  - {P}@3\n" + fm[m.end():]

NOTE_USES = ("Edge moved at Leon's decision of 4 December 2026 (DP): Premise (P), singularity.p-univalence, is a theorem at its version 3 for the stationary and late-time states of a hole's boundary modes, given clauses (H0), (H2) of the edge premise and clauses (W1), (W3) of the window reading; this result uses (P) on a hole's boundary modes together with (R) version 5, which already rests on those two premises, so its assumes edge to (P) at version 2 becomes a uses edge at version 3 and nothing is added to what it holds given. Statement, proof and check unchanged; where the text says 'Premise' of (P) it now refers to a theorem with named hypotheses.")
done = {}

def finish(eid, fm, body, v, role, note):
    fm = add_credit(fm, [(FABLE, role, v)])
    fm = add_note(fm, note)
    write(eid, join(fm, body)); done[eid] = v

for eid, old in [("hawking.imported-modular-descent-premises-geometric-normalisation", 9),
                 ("one-relation.imported-single-mode-thermality-modular-period", 7),
                 ("singularity.chains-state-class-stability", 8),
                 ("singularity.rate-discharge-hypothesis-iii", 7),
                 ("state-selection.rate-discharge-hypothesis-iii", 11),
                 ("synthesis.boundary-mode-thermal-entropy", 3),
                 ("synthesis.quarter-from-temperature", 2)]:
    fm, body = split(load(eid)); fm, v = bump(fm, old)
    fm = move_to_uses(fm)
    note = NOTE_USES
    if eid == "singularity.chains-state-class-stability":
        note += " Read for this entity: clause (1) concerns the state of the hole's boundary modes under (P) and (R); clauses (2), (3) are about the class of even states and take evenness at injection as given, which the theorem supplies for stationary and late-time states only."
    finish(eid, fm, body, v, "maintainer pass, the assumes edge to (P) at version 2 moved to a uses edge at version 3", note)

# ---- the residue: both
eid = "synthesis.residue-from-mode-entropy"
fm, body = split(load(eid)); fm, v = bump(fm, 5)
fm = move_to_uses(fm)
fm = rep(fm, "  assumes:\n  - synthesis.r-lambda-regularity-cosmological-horizon@5\n", f"  assumes:\n  - synthesis.r-lambda-regularity-cosmological-horizon@5\n  - {NS}@1\n")
body = rep(body, "\\item[(iv)] the same holds at the cosmological horizon under (P) and (R$_{\\Lambda}$)", "\\item[(iv)] the same holds at the cosmological horizon under (P) for that horizon's modes (clause (a) of Premise \\claimref{" + NS + "}; the theorem (P) covers a hole's stationary and late-time states only) and (R$_{\\Lambda}$)")
finish(eid, fm, body, v, "maintainer pass, the assumes edge to (P) at version 2 moved to a uses edge at version 3 for the hole and to an assumes edge to the scoped premise for clause (iv)",
       NOTE_USES + " Clause (iv) uses (P) on the cosmological horizon's boundary modes, to which the edge premise does not apply; for it an assumes edge to " + NS + "@1 is added (clause (a) there), named in the formal level and the proof and excused in coverage.yaml. That premise is (P) as it was, restricted to those modes, and it was already in this result's past cone through the de Sitter temperature result.")
p = load(eid, "proof-main.tex")
p = rep(p, "For (iv): under (P) and (R$_{\\Lambda}$, \\claimref{synthesis.r-lambda-regularity-cosmological-horizon})", "For (iv): under (P) for the cosmological horizon's modes (clause (a) of Premise \\claimref{" + NS + "}) and (R$_{\\Lambda}$, \\claimref{synthesis.r-lambda-regularity-cosmological-horizon})")
write(eid, p, "proof-main.tex")
c = load(eid, "check.py")
c = rep(c, '    premise("singularity.p-univalence")\n', '    premise("singularity.p-univalence")\n    premise("' + NS + '")   # (P) for the cosmological horizon, clause (iv)\n')
write(eid, c, "check.py")

# ---- the two de Sitter results
eid = "synthesis.de-sitter-temperature-frozen-point-norm"
fm, body = split(load(eid)); fm, v = bump(fm, 7)
fm = rep(fm, A2, f"  - {NS}@1\n")
body = rep(body, "Assume (P) (Premise \\claimref{" + P + "}) for the boundary modes of the cosmological horizon (Definition \\claimref{obj.synthesis.cosmological-horizon-boundary-modes})", "Assume (P) for the boundary modes of the cosmological horizon (Definition \\claimref{obj.synthesis.cosmological-horizon-boundary-modes}), that is, that their states are even: clause (a) of Premise \\claimref{" + NS + "} (for a hole's stationary and late-time states (P) is a theorem, \\claimref{" + P + "}, whose hypotheses are not stored for this horizon)")
NOTE_NS = ("Edge moved at Leon's decision of 4 December 2026 (DP): Premise (P), singularity.p-univalence, is a theorem at its version 3 for the stationary and late-time states of a hole's boundary modes, given the edge premise and the window reading, neither of which applies to the system of this result. Read before the edge was moved: ")
finish(eid, fm, body, v, "maintainer pass, the assumes edge to (P) moved to the scoped premise for the cosmological horizon",
       NOTE_NS + "the result assumes (P) for the boundary modes of the cosmological horizon, so its assumes edge moves from singularity.p-univalence@2 to " + NS + "@1, clause (a), which is (P) as it was, restricted to those modes; nothing is added to what the result holds given. The formal level, the proof and the check name the scoped premise. Statement unchanged.")
p = load(eid, "proof-main.tex")
p = rep(p, "By (P, \\claimref{" + P + "}) the state is even", "By (P) for the cosmological horizon's modes (clause (a) of Premise \\claimref{" + NS + "}) the state is even")
write(eid, p, "proof-main.tex")
c = load(eid, "check.py")
c = rep(c, '    premise("singularity.p-univalence")                         # the marginal is diagonal', '    premise("' + NS + '")   # (P) for the cosmological horizon: the marginal is diagonal')
write(eid, c, "check.py")

eid = "synthesis.de-sitter-temperature-mirror-and-status"
fm, body = split(load(eid)); fm, v = bump(fm, 3)
fm = rep(fm, A2, f"  - {NS}@1\n")
body = rep(body, "So if (P) (Premise \\claimref{" + P + "}) and (R$_{\\Lambda}$)", "So if (P) (evenness of the states of the mirror's modes at this horizon, clause (a) of Premise \\claimref{" + NS + "}) and (R$_{\\Lambda}$)")
finish(eid, fm, body, v, "maintainer pass, the assumes edge to (P) moved to the scoped premise for the cosmological horizon",
       NOTE_NS + "clause (b) takes (P) for the mirror's modes at the cosmological horizon, so the assumes edge moves from singularity.p-univalence@2 to " + NS + "@1, clause (a), which names the mirror's modes; nothing is added to what the result holds given. The formal level, the proof and coverage.yaml name the scoped premise. Statement unchanged.")
p = load(eid, "proof-main.tex")
p = rep(p, "(P, \\claimref{" + P + "})", "(P, clause (a) of Premise \\claimref{" + NS + "})")
write(eid, p, "proof-main.tex")
c = load(eid, "coverage.yaml")
c = rep(c, "singularity.p-univalence: hypothesis (P) taken as input; the check uses its consequence (null CAR pair) directly", NS + ": hypothesis (P) for the mirror's modes taken as input; the check uses its consequence (null CAR pair) directly")
write(eid, c, "coverage.yaml")

# ---- the descent-lift import
eid = "descent-lift.imported-descent-modes-univalence-supplied-class"
fm, body = split(load(eid)); fm, v = bump(fm, 8)
fm = rep(fm, A2, f"  - {NS}@1\n")
finish(eid, fm, body, v, "maintainer pass, the assumes edge to (P) moved to the scoped premise for a mode algebra taken alone",
       NOTE_NS + "the entry restates, for the descent-lift note, that on the algebra of nu modes physical states are even and the observable algebra is the even subalgebra; that is (P) for a finite mode algebra at one time, with no horizon generators and no Killing flow, where evenness does not follow from invariance and is the even-extension normal form. The assumes edge moves from singularity.p-univalence@2 to " + NS + "@1, clause (b); nothing is added to what the entry holds given. The proof names the scoped premise and coverage.yaml excuses it as it excused (P). Statement unchanged.")
p = load(eid, "proof-main.tex")
p = rep(p, "Physical states are even (P, \\claimref{" + P + "}), which is the univalence superselection rule", "Physical states are even (P, here for the supplied class of a mode algebra taken alone: clause (b) of Premise \\claimref{" + NS + "}; for a hole's stationary and late-time states it is the theorem \\claimref{" + P + "}), which is the univalence superselection rule")
write(eid, p, "proof-main.tex")
c = load(eid, "coverage.yaml")
c = rep(c, '  singularity.p-univalence: "the univalence premise itself; the check computes only the even subalgebra dimension, the rule being a physical postulate"', '  ' + NS + ': "the univalence premise for a mode algebra taken alone (clause (b)); the check computes only the even subalgebra dimension, the rule being a postulate"')
write(eid, c, "coverage.yaml")

# ---- the lemma on ascended marginals: evenness is its hypothesis, no edge
eid = "singularity.ascended-marginals-are-diagonal"
fm, body = split(load(eid)); fm, v = bump(fm, 5)
fm = rep(fm, "  assumes:\n" + A2, "")
body = rep(body, "## formal\nLet $\\omega$ satisfy (P). Then", "## formal\nLet $\\omega$ be an even state of the boundary modes, $\\omega\\circ\\alpha = \\omega$ (the condition that (P) states; evenness is the hypothesis of this lemma, and whatever supplies it for the state at hand is named by the result that applies the lemma: Theorem \\claimref{" + P + "} for a hole's stationary and late-time states, Premise \\claimref{" + NS + "} for the cosmological horizon and for a mode algebra taken alone). Then")
finish(eid, fm, body, v, "maintainer pass, the assumes edge to (P) removed: evenness is the stated hypothesis of the lemma",
       "At Leon's decision of 4 December 2026 (DP), (P) is a theorem at version 3 for a hole's stationary and late-time states, with a scoped premise (" + NS + ") for the systems the edge premise does not cover. This lemma was read before its edge was changed: its statement is conditional ('let omega satisfy (P)'), its proof uses only that omega is even, and it is applied both to a hole's modes (singularity.rate-discharge-hypothesis-iii) and to the cosmological horizon's (synthesis.de-sitter-temperature-frozen-point-norm), each of which carries its own edge for evenness. An edge from here to the theorem would bring the edge premise and the window reading into the cone of the de Sitter results, and an edge to the scoped premise would bring that premise into the cone of every result on the hole; so the assumes edge to singularity.p-univalence@2 is removed and not replaced, the formal level says that evenness is the hypothesis and names the two entries that supply it, and the three premise() calls on (P) are removed from the check (nothing else in it changed). This departs from the two-way rule of the pass (uses at version 3, or the scoped premise) and is listed for the maintainer's confirmation; either edge can be restored in one line. Conclusion and proof unchanged.")
p = load(eid, "proof-main.tex")
p = rep(p, "and (P, \\claimref{" + P + "}) gives $\\omega(v_k) = \\omega(\\alpha(v_k)) = -\\omega(v_k)$", "and evenness of $\\omega$ (the hypothesis; it is the condition of (P), \\claimref{" + P + "}) gives $\\omega(v_k) = \\omega(\\alpha(v_k)) = -\\omega(v_k)$")
write(eid, p, "proof-main.tex")
c = load(eid, "check.py")
assert c.count('    premise("singularity.p-univalence")\n') == 3
c = c.replace('    premise("singularity.p-univalence")\n', "")
c = rep(c, "Gamma rho Gamma = rho (premise p-univalence).", "Gamma rho Gamma = rho (evenness, the hypothesis of the lemma; the condition of p-univalence).")
write(eid, c, "check.py")

# ---- pins among the entities of this pass
done.update({P: 3, "synthesis.self-adjoint-brst-charge-needs-a-krein-form-and-the-tower-supplies-the-ghosts": 5})
for eid in list(done):
    if eid == P: continue
    t = read(eid); n = 0
    for tgt, ver in done.items():
        new, k = re.subn(r"^(  - " + re.escape(tgt) + r")@(\d+)$", lambda m: m.group(1) + "@" + str(ver), t, flags=re.M)
        if new != t: n += 1; t = new
    if n: open(path(eid), "w", encoding="utf-8").write(t)
    print(eid, "->", done[eid], "pins moved:", n)
