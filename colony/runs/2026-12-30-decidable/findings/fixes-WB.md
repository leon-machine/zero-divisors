# fixes-WB: fix round, run 2026-12-30-decidable (referee RW)

check4: pending (orchestrator). Gates run here: runcheck.py on both check files (7 of 7 and 6 of 6 pass) and
tp.lint on the three entities (0 errors, 0 warnings).

## synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form (SOUND WITH FIXES): all six applied
1. Clause (2): the referee's sentence added verbatim ("For N(Gbar) orientable this class is, up to sign, the
   integral Bockstein of w_q(N(Gbar)) u x, since e(L + L) = beta x and w_q is the reduction of e; so it depends
   on N(Gbar) only through w_q."). Labelled: the general reading rests on two classical identities cited from
   memory (e(L+L) = beta x; c u beta x = +- beta(rho(c) u x)); on the pair it is computed. Proof of (2) says the
   same. The check now computes the Bockstein of w_2 x in the cell model (half the coboundary of the integral
   lift of eps_1 (x) kappa_2) and pins that it equals the product class, 2 mod 4.
2. Clause (5) and the last sentence of the proof of (5): replaced by the referee's wording (no stable class
   separates the two rank-four bundles; the obstruction is nevertheless determined by x and the stable class
   w_2(N(Gbar)), h mod 2 on wall B and 0 on wall A). The phrase "not a stable class" is gone at every level,
   including the extraction note.
3. Technical: "vanishes always" is now "vanishes whenever x^2 = 0"; "the unstable class that decides" is now
   "the class that decides on this pair (in general it is a necessary condition only)".
4. Added in clause (5), in "Not shown", in technical, in the one-liner and in the note: it is not shown that the
   ring data together with N(Gbar) determine k.
5. One-liner: "and the Kunneth formula" added.
6. Lay: "The difference is in how the directions of the two kinds are arranged along the wall".
Bridge note: the entity now cites the codimension-five eigenbundle result for the candidate walls on
L(4,1) x S^4 (quoted for the link, not a premise; not decided).
No rebuttal. I accept the referee's point in full: my statement that the obstruction is not stable was wrong as
a description of the invariant; it is true only of the two bundles compared.

## synthesis.two-sided-rung-count-equals-the-one-sided-count-above-half-the-wall-dimension (OVERSTATED in (5)): restated at every level
1. Clause (4): fifth case added in the referee's wording (k_2 = k_1 whenever k_1 is the least k for which the
   isomorphism N(Gbar) + L + N = N(Gbar) + R^k has a solution, in particular whenever k_1 = ht(x)); proof added
   (one paragraph, from clause (1) and the cited clause (3)).
2. Clause (5): restated. "Every stored wall whose one-sided count is determined falls under (4)" is removed.
   Now: a list of the stored walls that fall under the first four cases; the powers (RP^n)^N of the stored
   product result, on sides with p >= 2, q >= 1 and nN >= 2k, do not, and agree by the fifth case; the instance
   (RP^3)^3, d = 9, type (4,6), k_1 = 4 is named. The necessary conditions for a difference now include
   "k_1 exceeds the least k the isomorphism allows".
3. One-liner, technical, lay, extraction note: "every stored wall with a determined count" replaced by "the
   stored walls listed in clause (5), by one of the five cases". Title changed from "equality above half the
   dimension" to "an inequality and five cases of equality" (the id is unchanged).
4. The product result is pinned (uses and premise()), and a sixth check builds the (RP^3)^3 wall (product of
   three unit even elements of Cl(3,0) spanning the dying line, cometric of type (4,6), single valued, the line
   an eigenline of eigenvalue t), computes ht(x_1 + x_2 + x_3) = 4 modulo 2, and asserts that none of the first
   four cases holds there. The table check now says in a comment why the cases are read at k_1 (on those walls
   the stored lower bound follows from the isomorphism alone, so k_2 = k_1), and pins all 25 case codes.
5. "k_2 <= k_1 is not true by definition": said in clause (1), in the opening of the proof of (1), in the
   technical and lay levels and in the one-liner (it needs the three homotopies).
No rebuttal. The referee's counterexample to my clause (5) is right; the gap was mine (the list of 25 walls
left out the product result of 22 December, which I had read).

## synthesis.imported-euler-class-of-oriented-vector-bundles (SOUND WITH FIXES): both applied
1. "over a paracompact space B" in the formal statement and the one-liner; the note says it is the source's
   standing assumption as the summary reports it. (My own fetch summary had reported no such hypothesis in the
   definition; the two summaries disagree, and the stronger hypothesis is the safe one. The source should be
   read page by page before anything else is built on the difference.)
2. The last sentence of (vi) is moved out of the list and marked "Remark (the store's, not the source's)".
The statement that the source was read through a machine summary of a scan is kept, and added to the one-liner.

## Changes to "Decisions for Leon" (findings/attack-WB.md)
- Decision 3 (restating the success clause of op.wall-class-invariant): the proposed text should not say that
  the isomorphism class of N(Gbar) is what decides. Say: "a datum of N(Gbar) has to be added (on the pair found,
  w_2(N(Gbar)) through the Bockstein of w_2 x); whether the ring data with N(Gbar) determine k is open."
- The proposed `known` text for op.eigenbundle-class-of-degenerations: replace "on every stored wall with a
  determined count" by "on the stored walls listed in the result, by one of five cases".
- New, small: the two classical identities used for the Bockstein reading are cited from memory; if Leon wants
  that reading as a theorem they need a derivation or an import (recommendation: leave as a labelled remark).
- Unchanged: the Euler-class import, Kunneth as background or import, Dold-Whitney only if dimension four is
  wanted, no redefinition of the rung count.

## Not fixed / could not fix
Nothing outstanding. check4 and the mutation test were not run (orchestrator).

## Second pass (referee RW, section "Second pass"): two-sided count, three wording fixes applied
(a) n = 1 excluded. Formal (5): "The powers (RP^n)^N, 2 <= n <= 8, N >= 2, of the stored product result";
    proof of (5): "For n >= 2, on sides with p >= 2, q >= 1 and nN >= 2 k_1", with a sentence that (RP^1)^N is a
    torus with k_1 = 2, the first case.
(b) "dimension nine" corrected to eight. Technical: "the stored powers of RP^n, n >= 2, in dimension
    nN >= 2 k_1 (eight at the least) on sides"; extraction note: "for n >= 2 in dimension nN >= 2k, eight at the
    least". The proof names (RP^2)^4, k_1 = 4, d = 8, and says that the existence of a tame wall with such a side
    there is not examined.
(c) Formal (5), after "clause (4))": ", given its imported Kunneth formula".
Check: the sixth function now pins ht = 2 on (RP^1)^N for N = 2, 4, 6 (first case), ht = 4 on (RP^2)^4 with
d = 8 = 2 k_1, ht = 4 on (RP^2)^3 with d = 6 < 8 (second case), and that eight is the least dimension nN with
n >= 2, N >= 2 and nN >= 2 ht. runcheck: 6 of 6 pass; tp.lint: 0 errors, 0 warnings.
check4: pending (orchestrator). No rebuttal; nothing outstanding.

## Final gate (W215, proof never cites a premise): fixed by citing at the step of use
- rung-count-depends-on-the-negative-eigenbundle: proof (1) now cites the codimension-three eigenbundle result
  (the position vector on S is a symmetric involution with eigenbundles of rank two) and sheaf.degeneration-sheaf
  (the induced form on the complement of the dying line is nondegenerate of signature (3,2)).
- two-sided-rung-count: proof (1) cites sheaf.degeneration-sheaf (signature (p-1, q) of the induced form);
  proof (4), k = 2, cites std-algebra.spin-double-cover (unit even elements of Cl(3,0) are the rotors) and
  sheaf.imported-real-line-bundles (a line with the transition signs of N is isomorphic to N).
No pin removed. Store check layers 1 to 3: no W or E line for the three entities; runcheck 7/7 and 6/6; lint clean.
