from fm import *
P = "singularity.p-univalence"
NS = "synthesis.premise-univalence-outside-the-edge-premise"
ND = "singularity.number-diagonal-dynamics-models-scrambling-derived"
AM = "singularity.ascended-marginals-are-diagonal"

# --- the third user of the lemma: an assumes edge to the scoped premise, clause (b)
fm, body = split(load(ND)); fm, v = bump(fm, 4)
fm = rep(fm, f"  - {AM}@5\n  assumes:\n  - singularity.l-boundary-mode-locality@2\n", f"  - {AM}@6\n  assumes:\n  - singularity.l-boundary-mode-locality@2\n  - {NS}@1\n")
fm = add_credit(fm, [(FABLE, "maintainer pass, an assumes edge to the scoped univalence premise added (the lemma on ascended marginals no longer carries (P)), pin of the lemma moved", v)])
fm = add_note(fm, "Edge added at Leon's decision of 4 December 2026 (DP). Up to its version 5 the lemma " + AM + " carried an assumes edge to (P), and this result held given (P) through it; at version 6 the lemma takes evenness as the hypothesis of its statement and carries no edge, each result that applies it naming what supplies the evenness. This result applies the lemma to the state of the boundary modes at any time of the internal dynamics, from injection on, which is not a stationary or late-time state, so the theorem (P) version 3 does not supply it; it is clause (b) of " + NS + " (states at one time). An assumes edge to that premise at version 1 is added, named in the proof and excused in coverage.yaml; the pin of the lemma moves to @6. This keeps what the result held given (it was (P), it is (P) restricted to such states). Statement and check unchanged. The entity is not a direct dependant of (P); it was edited because the change to the lemma would otherwise have left its use of evenness unrecorded.")
write(ND, join(fm, body))
p = load(ND, "proof-main.tex")
p = rep(p, "With Theorem \\claimref{" + AM + "} fixing the off-diagonal entries at zero, each $\\varrho_k$ is constant in time.", "With Theorem \\claimref{" + AM + "} fixing the off-diagonal entries at zero, each $\\varrho_k$ is constant in time; the hypothesis of that theorem, that the state is even, is for a state at one time of the internal dynamics clause (b) of Premise \\claimref{" + NS + "}.")
write(ND, p, "proof-main.tex")
c = load(ND, "coverage.yaml")
c = rep(c, "untouched_premises:\n", "untouched_premises:\n  " + NS + ": \"supplies evenness of the state, the hypothesis of the lemma on ascended marginals; no computable content\"\n")
write(ND, c, "coverage.yaml")
print("ND ->", v)

# --- the scoped premise: clause (b) names states at one time
t = load(NS)
t = rep(t, "\\item[(b)] \\emph{(A mode algebra taken alone.)} The supplied class of states of the boundary-mode algebra on finitely many modes, considered at one time and without reference to a horizon's generators, as in the descent on $\\nu$ modes: the supplied class is the class of even states.",
 "\\item[(b)] \\emph{(States at one time, and a mode algebra taken alone.)} A state of the boundary-mode algebra considered at one time and not assumed stationary, for instance at injection or during the internal dynamics; and the supplied class of states of the mode algebra on finitely many modes, taken without reference to a horizon's generators, as in the descent on $\\nu$ modes: the supplied class is the class of even states.")
t = rep(t, "and the import of the descent's mode results for the descent-lift note (\\claimref{descent-lift.imported-descent-modes-univalence-supplied-class}), under clause (b).",
 "the import of the descent's mode results for the descent-lift note (\\claimref{descent-lift.imported-descent-modes-univalence-supplied-class}), under clause (b); and the result that number-diagonal dynamics keeps every marginal (\\claimref{" + ND + "}), which applies the lemma below to the state at any time of the internal dynamics, under clause (b).")
t = rep(t, "(b) the supplied state class of a mode algebra taken\n      alone, used by descent-lift.imported-descent-modes-univalence-supplied-class.", "(b) a state at one time, not assumed stationary, and the supplied state class of a mode\n      algebra taken alone, used by descent-lift.imported-descent-modes-univalence-supplied-class and by\n      " + ND + " (which held given (P) through the lemma on ascended\n      marginals until that lemma's edge was removed).")
t = rep(t, "an assumes edge runs from each of the four.", "an assumes edge runs from each of the five.")
t = rep(t, "Three stored results use\n      (P) on systems to which the edge premise does not apply", "Five stored results use\n      (P) on systems or states to which the edge premise does not apply")
t = rep(t, "Three results on the cosmological horizon and one import for the descent-lift note assume it.", "Three results on the cosmological horizon, one import for the descent-lift note and one result on the internal dynamics of the boundary modes assume it.")
t = rep(t, "The second is a finite algebra of modes taken on its own, at one time, as in the descent on a few modes.", "The second is a state considered at one time and not assumed settled, or a finite algebra of modes taken on its own, as in the descent on a few modes.")
t = rep(t, "the supplied state class of a finite mode algebra taken alone, where evenness is the even-extension normal form with no observable content; assumed by the de Sitter temperature results and the descent-lift import.", "states at one time and the supplied state class of a finite mode algebra taken alone, where evenness is the even-extension normal form with no observable content; assumed by the de Sitter temperature results, the descent-lift import and the result on number-diagonal dynamics.")
write(NS, t)

# --- (P): scope (b) points at the scoped premise; the note counts
t = load(P)
t = rep(t, "changing no expectation of an observable (clause (vii) of that theorem, proved for finite windows; Theorem \\claimref{synthesis.univalence-even-extension-split}(i)).", "changing no expectation of an observable (clause (vii) of that theorem, proved for finite windows; Theorem \\claimref{synthesis.univalence-even-extension-split}(i)); a result that needs it as an input takes it from clause (b) of the scoped premise named next.")
t = rep(t, "the lemma on ascended marginals, whose hypothesis is evenness of an arbitrary state, carries no edge to either (its callers do).", "the lemma on ascended marginals, whose hypothesis is evenness of an arbitrary state, carries no edge to either (its three callers do, one of them by an edge to the scoped premise added in this pass).")
write(P, t)

# --- the lemma's note
t = load(AM)
t = rep(t, "and it is applied both to a hole''s modes (singularity.rate-discharge-hypothesis-iii) and to the cosmological horizon''s (synthesis.de-sitter-temperature-frozen-point-norm), each of which carries its own edge for evenness.", "and it is applied to a hole''s stationary state (singularity.rate-discharge-hypothesis-iii, which has its own edge to the theorem), to the cosmological horizon''s modes (synthesis.de-sitter-temperature-frozen-point-norm, its own edge to the scoped premise) and to the state at any time of the internal dynamics (" + ND + ", which had no edge of its own and is given one to the scoped premise in this pass, so that its use of evenness stays recorded).")
write(AM, t)
