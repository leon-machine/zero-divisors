from fm import *
import shutil
E = "singularity.p-univalence"
SA = "synthesis.univalence-of-killing-stationary-states-of-the-generator-modes"
t = load(E); fm, body = split(t)
fm, v = bump(fm, 2)
fm = rep(fm, "title: '(P): univalence'", "title: '(P): univalence of the stationary and late-time states of the boundary modes'")
fm = rep(fm, "status: postulate", "status: proved")
fm = rep(fm, "tags: [univalence, grading-and-parity]", "tags: [univalence, grading-and-parity, superselection, car-algebra]")
fm = add_credit(fm, [
 (LEON, "decision of 4 December 2026 (DP): (P) to become a theorem for stationary and late-time states, assuming the edge premise and the window reading, with a scoped premise for the cases the edge premise does not cover", v),
 (FABLE, "maintainer drafting of version 3: status postulate to proved, the derivation stationary-and-late-time-states from the univalence theorem for the generator modes, its proof and check, and the scope and status notes", v)])
fm = add_amendment(fm, v, "restatement", "the statement was held as a postulate with no derivation and with no scope ('physical states of the boundary modes are even'); for states invariant under the Killing flow and for late-time limits it follows from clauses (H0), (H2) of the edge premise and clauses (W1), (W3) of the window reading, while for a state at one time or a finite system alone it does not follow from invariance and is a normal form; the statement now names its hypotheses and its scope", "check.py::check_even_state_restricted_to_window_ladders_has_no_odd_expectation")
deriv = ("about:\n- obj.singularity.grading-parity-automorphism\n- obj.hawking.continuum-mode-space\n"
 "derivations:\n- name: stationary-and-late-time-states\n  uses:\n  - " + SA + "@1\n"
 "  assumes:\n  - synthesis.premise-boundary-state-regular-at-the-edge@2\n  - synthesis.premise-window-reading-of-the-atom-ladders@1\n"
 "  proof: proof-stationary-and-late-time-states.tex\n"
 "checked_by:\n- kind: proof\n  derivation: stationary-and-late-time-states\n"
 "- kind: check\n  ref: check.py::check_even_state_restricted_to_window_ladders_has_no_odd_expectation\n"
 "- kind: check\n  ref: check.py::check_mean_of_separated_translates_of_an_odd_element_is_small_in_every_state\n"
 "- kind: check\n  ref: check.py::check_grading_of_the_atom_ladder_is_conjugation_by_the_volume_element\n"
 "lineage:\n  motivated_by:\n  - singularity.imported-univalence-superselection-rule\n  - synthesis.univalence-even-extension-split\n")
fm = rep(fm, "about:\n- obj.singularity.grading-parity-automorphism\n", deriv)
fm = rep(fm, "    note: 'Postulate with no derivation, so no edges; levels and typing record only.'", "    note: 'Typing record of versions 1 and 2, when the entity was a postulate with no derivation and no edges; since version 3 it is proved and has one derivation (see maintainer_pass_2026_12_04).'")
fm = add_note(fm, "Version 2 -> 3, at Leon's decision of 4 December 2026 (DP): status postulate to proved, with one derivation (stationary-and-late-time-states) that uses " + SA + "@1 and assumes synthesis.premise-boundary-state-regular-at-the-edge@2 (only its clauses (H0), (H2) are used) and synthesis.premise-window-reading-of-the-atom-ladders@1 (only (W1), (W3)). The version 2 sentence is kept verbatim in the status note; the statement is scoped to stationary and late-time states, with the even-extension normal form for a state at one time and a finite system alone, and the scoped premise synthesis.premise-univalence-outside-the-edge-premise for the systems the edge premise does not cover (the cosmological horizon; the supplied class of a mode algebra taken alone). Proof file and check.py added. Circularity read off the graph: the past cone of the theorem used holds the four foundation postulates and none of (P), (Q), (R), (H_E) or the window reading. Direct dependants: those that use (P) on a hole's boundary modes together with (R) version 5 move from an assumes edge at version 2 to a uses edge at version 3; the two results on the cosmological horizon and the descent-lift import move their assumes edge to the scoped premise; the result on the residue carries both; the lemma on ascended marginals, whose hypothesis is evenness of an arbitrary state, carries no edge to either (its callers do). The title names the scope.")
i = body.index("## formal")
write(E, join(fm, body[:i] + open("p_body.md", encoding="utf-8").read()))
shutil.copy("p_proof.tex", path(E, "proof-stationary-and-late-time-states.tex"))
shutil.copy("p_check.py", path(E, "check.py"))
print("P ->", v)
