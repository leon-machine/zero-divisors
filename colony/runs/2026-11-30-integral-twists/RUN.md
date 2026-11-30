# Run 2026-11-30-integral-twists

LAB = /home/claude/zero-divisors (branch run/2026-11-30-integral-twists, from main at 57548e9, already
checked out). Session name for the entity: 2026-11-30-integral-twists. Author's model for credit: Claude
Fable 5.2. Referee: Claude Opus 5.5, blind. Read colony/BRIEF.md (standards) first; this file overrides it.

## Request
Leon, 30 November 2026: after a survey of the whole graph for cross-links between number theory, geometric
algebra and the chain from the bit to number, "do 1 first". Idea 1 is the reading of the three admissible
twists of a horizon array as the integral ones, with the exact entropy at twist one third and what it does
to the count unit. Lean method: one author, one blind referee, one fix round.

## What is already stored (read all three in full before anything else; do not re-prove them)
- synthesis.window-energy-tests-with-free-spacing-admit-twists-half-third-and-quarter (the parent): the
  ground test is the conic (delta - 1/2)^2 = (1 - r^2)/12; both tests hold at (1, 1/2), (1/2, 1/4),
  (sqrt(2/3), 1/3); these are fixed points of involutions of eta quotients (clause (ii) gives
  Phi_{1/3} = eta(2s) eta(3s)/(eta(s) eta(6s)), invariant under s -> -1/(6s)); the entropy at twist 1/3 is
  stored only as "a value in (0.29379, 0.29380)", and "the number of arrays carrying ln 2 lies in
  (2.35, 2.36)"; clause (iv) says which clauses of (Q) select which point, and that the two energy
  equalities do not fix the slope.
- synthesis.thermal-test-on-the-ground-conic-holds-at-exactly-three-points: no fourth point (interval
  arithmetic).
- synthesis.imported-theta-function-identities: products, the transformation tau -> -1/tau of the three
  theta functions and of eta, Jacobi's quartic identity, theta_2 theta_3 theta_4 = 2 eta^3.
So the self-duality of the three arrays is NOT new and must not be presented as new. Also read
op.residue-killing-weights (labcli get_open_problem), synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages,
synthesis.half-integer-weight-array-carries-half-ln2, synthesis.the-residue-requires-two-arrays-per-unit-on-average-and-fixes-no-grouping,
synthesis.state-of-a-new-rung-unique-symmetric-extension-is-the-half-weight, synthesis.premise-superposition-over-the-integers (F3),
synthesis.chsh-over-the-rationals-pure-states-on-a-circle-and-the-pell-records and
synthesis.pell-values-are-the-running-maxima-of-the-pure-state-chsh-values-over-the-rationals.

## What the orchestrator found (numerics at 40 digits; nothing here is proved yet)
With x = e^{-pi r} in the dual channel, the partition function of the array of twist delta at window
ratio r is Z_delta(r) = x^{-1/12} prod_{n>=1} (1 + t x^{2n-1} + x^{4n-2}), t = 2 cos 2 pi (delta - 1/2)
(triple product and the stored inversion). Then:
1. The pair factor 1 + t y + y^2 has integer coefficients exactly when t is one of 2, 1, 0, -1, -2, that
   is delta - 1/2 in {0, 1/6, 1/4, 1/3, 1/2} up to sign: the twists whose rotor e^{2 pi J (delta - 1/2)} is
   integral over Z (lies in Z, Z[omega] or Z[J]); this is the crystallographic restriction. For t = 2, 1, 0
   (delta = 1/2, 1/3, 1/4) the function is an eta quotient with the stored self-duality r -> c/r. For
   t = -1, -2 (delta = 1/6 and 0) the would-be constant is negative (next item), so there is no real
   self-dual point.
2. If Z_delta(r) = Z_delta(c/r) exactly, comparing the two ends (ln Z ~ pi r/12 as r -> infinity,
   ln Z ~ -(pi/r) B_2(delta) as r -> 0) forces c = -12 B_2(delta) = 1 - 12 (delta - 1/2)^2. So the ground
   conic is the locus r^2 = c: the ground test says "r is the would-be self-dual point", and the thermal
   test (mean energy zero) then holds at a self-dual point because ln Z is stationary there. Check whether
   the parent already says this; if it does, cite it and do not restate it as new.
3. In Weber's functions on the imaginary axis (f, f_1, f_2 as real functions of r, f(r) = x^{-1/24}
   prod(1 + x^{2n-1}), f_1(r) = x^{-1/24} prod(1 - x^{2n-1}), f_2(r) = sqrt2 x^{1/12} prod(1 + x^{2n})):
   Z_{1/2}(r) = f(r)^2, Z_{1/4}(r) = f(2r), Z_{1/3}(r) = f_1(3r)/f_1(r) (from 1 + y + y^2 = (1 - y^3)/(1 - y)).
   With f(1/r) = f(r), f_1(1/r) = f_2(r) and f_1(2r) f_2(r) = sqrt2 the three dualities are one line each.
4. The exact value: Z_{1/3}(sqrt(2/3))^3 = 1 + sqrt2, so the entropy there is (1/3) ln(1 + sqrt2).
   (Z^3 is a root of x^2 - 2x - 1, Z^6 of x^2 - 6x + 1, to 40 digits.) Two proof routes:
   (a) Schlafli's modular equation of degree three, (u/v)^6 + (v/u)^6 = (uv)^3 - 8/(uv)^3 for u = f(tau),
       v = f(3 tau) (verified numerically). Shifted by tau -> tau + 1 it reads, for u = f_1(tau),
       v = f_1(3 tau): (v/u)^6 - (u/v)^6 = (uv)^3 + 8/(uv)^3. At the fixed point u v = sqrt2 (from item 3),
       so Z^6 - Z^{-6} = 4 sqrt2, Z^6 = 3 + 2 sqrt2 = (1 + sqrt2)^2. Schlafli's equation is not stored: on
       this route it is a named classical hypothesis in the statement and its import is Leon's decision.
   (b) Without it: the degree-three theta identity theta_3(tau) theta_3(3 tau) = theta_4(tau) theta_4(3 tau)
       + theta_2(tau) theta_2(3 tau) (verified numerically in Weber form) has an elementary proof by the
       turn (m, n) -> ((m + 3n)/2, (m - n)/2) of the lattice with form m^2 + 3 n^2, which carries integer
       pairs with m + n odd to pairs of half-odd numbers: a rotor of order six, in the store's language.
       With the stored imports (quartic identity, the product of the three thetas), the duplication
       f f_1 = f_1(2 .), and the relations at the fixed point, the values may be determined algebraically.
       The orchestrator has NOT checked that this system pins Z; test it before relying on it. Leon prefers
       derivation in the entity to import where the proof is short.
5. ln(1 + sqrt2)/ln 2 is irrational ((1 + sqrt2)^a = 2^b is impossible for integers a, b not both zero:
   norms in Z[sqrt2] are (-1)^a and 4^b). So no whole number of twist-1/3 arrays at their self-dual point,
   alone or with half- and quarter-twist arrays, carries a whole number of bits.
6. 1 + sqrt2 is the fundamental unit of Z[sqrt2], the unit behind the stored Pell records of the CHSH
   values over the rationals. Whether this is more than two appearances of one unit is not known.

## The task
One entity (two only if the count-unit consequence needs its own). Prove what can be proved; label the rest.
A. The classification: integral twists; the two excluded by the sign of the duality constant; with the
   stored uniqueness theorem, "an array passes both tests exactly when its twist rotor is integral over Z
   and its self-dual point is real". State exactly which direction is proved here and which is the stored
   theorem.
B. The exact entropy at twist one third, by route (b) if it closes and is short, otherwise by route (a)
   with the hypothesis named in the statement and in the title or one-liner. Give the exact closed forms of
   the related stored numbers (arrays per ln 2: 3 ln 2/ln(1 + sqrt2); entropy per thermal period).
C. The consequence for op.residue-killing-weights, stated at the strength earned. Read the problem and the
   parent's clause (iv) first. The candidate statement: if a registered unit carries a whole number of bits
   (say exactly what stored result or premise gives that: the rung as a two-state system, the stored
   unique symmetric extension with weight one half, or only "entropy matching"), then the twist-1/3 slope
   is excluded with no clause of (Q), and the admissible arrays are the half-twist array and its
   particle-hole halves. Say plainly whether this derives "one unit is two arrays" without the area law,
   or only narrows three slopes to one family. Do not claim the former unless every step is stored or
   proved.
D. The link to the foundation: the twist as a rotor integral over the integers of F3. A Reading, argued,
   unless a stored premise actually requires integrality.
E. The Pell unit: an observation in the Reading unless you can prove a relation between the two results.

## Kill conditions (registered now)
- K1. The exact value fails (Z^3 is not 1 + sqrt2) or neither proof route closes: then clause B is filed as
  computed with the numerical enclosure only, or not at all.
- K2. The parent or another stored result already contains A, B or C in substance: cut what is stored and
  say so; if nothing new is left, file nothing and report that.
- K3. The count-unit consequence needs the area law or a clause of (Q) after all: then C is stated as
  conditional on it, and the open problem's record says the lead did not move it.
- K4. Integrality of the twist is not required by any stored premise and the classification is only a
  description: then D stays a Reading and the title must not suggest a derivation from the foundation.

## How the result is filed
As on 26, 27 and 30 November: write directly into ONE new folder you own, store/claims/<new-id>/ with
entity.md, proof-main.tex, check.py. Copy the structure of
store/claims/synthesis.thermal-test-on-the-ground-conic-holds-at-exactly-three-points/ and of the parent
(front matter, four levels, extraction note with decisions for the maintainer, subject thermality unless
another fits better). `extraction.open_problem: op.residue-killing-weights`. `proposed_by: {kind: ai,
session: 2026-11-30-integral-twists}`, `ai_involved: 'yes'`, credit Leon Butler (direction) and Claude
Fable 5.2 (proposal, proof and drafting), source `run 2026-11-30-integral-twists`. Pin premises as
id@version under derivations[].uses, call premise("id") in each check function that relies on one, and
cite EVERY pinned premise with \claimref{id} in proof-main.tex where it is used (the store-level check
W215 fails otherwise). Pin only what the proofs use. Status proved only for what is proved.
You must not: edit any other store file (you may APPEND a reference entry to store/references.yaml with
cat >> after checking the key is absent); edit store/open_problems.yaml (write your proposed text in the
findings file); create postulate or imported entities or assumes edges (list them as decisions); run git
commit, push, checkout, stash or reset; spawn agents; touch anything outside LAB except
/home/claude/scratch/twists/.
Scratch: colony/runs/2026-11-30-integral-twists/work/. Findings:
colony/runs/2026-11-30-integral-twists/findings/attack.md, written before computing (routes, choice, kill
conditions) and kept current; it ends with "Proposed text for the open-problem record" and "Decisions for
Leon".

## Gates (all clean before you report)
    python -m tp.lint <id> --store store
    python -m tp.checkone <id> --store store
    python -m tp.mutants <id> --store store        # once, when the checks are final; no W413
    python -m tp check --store store --layers 1,2,3,5 --keep-going --author leon > /tmp/store-twists.log 2>&1
The last must end "0 error(s), 3 warning(s)", the same as main (baseline-layers1235.log in the run folder),
with no line naming your entity except information lines.

## Language rules
- Real geometric algebra. No bare imaginary unit: on the imaginary axis everything here is a real function
  of r, so state and prove on the real variable r wherever possible (x = e^{-pi r}); where a modular
  variable is needed use tau = I_4 r as the stored import does, numbers in span{1, I_4}. The twist's rotor is
  e^{2 pi J z} with J the unit bivector of its plane; follow store/conventions.md (the unit principle).
- Check: exact arithmetic only (Fractions, GA.py; integer interval arithmetic with outward rounding for
  enclosures, as the three-points check does; reuse its helpers). No floats, no true division on ints, no
  math/random/mpmath. Algebraic identities among sqrt2 and sqrt3 are checked exactly in Q(sqrt2), Q(sqrt3)
  with pairs of Fractions. Make perturbed integer literals fail.
- No em dashes; never "honest"/"honestly"; never "load-bearing"; Q(v) for the square of a vector; macros
  only from store/notation.yaml; no agent, run or method names in store text; literature flagged as read or
  from memory in the extraction note only. Title at most 90 characters, a name and not the statement.
- Transport-essential / convenient / absent stated (this is almost certainly transport-absent).

## Standards
Candour over enthusiasm. The duality is stored; what is new is small: one exact value, one exclusion, one
classification. File it at that size. If a kill condition fires, that is the result.
