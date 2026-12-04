import re, textwrap, yaml
PATH = "/home/claude/phys-graph/store/open_problems.yaml"
t = open(PATH, encoding="utf-8").read()
ORIG = t
KF = "synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields"
KA = "synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy"
KBG = "synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order"
KBR = "synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops"
HA = "synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets"
HB1 = "synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states"
HB2 = "synthesis.split-of-q-under-the-edge-premise-and-the-window-reading"
SA = "synthesis.univalence-of-killing-stationary-states-of-the-generator-modes"
SB = "synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics"
NS = "synthesis.premise-univalence-outside-the-edge-premise"
KERR = "synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces"
CH = "synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order"

def span(rid):
    i = t.index("- id: " + rid + "\n"); j = t.find("\n- id: ", i + 5)
    return i, (j + 1 if j > 0 else len(t))

def wrap(text, indent):
    return "".join(indent + l + "\n" for l in textwrap.wrap(" ".join(text.split()), 112 - len(indent), break_long_words=False, break_on_hyphens=False))

def edit(rid, fn):
    global t
    i, j = span(rid)
    t = t[:i] + fn(t[i:j]) + t[j:]

def append_known(rid, text):
    def fn(r):
        a = r.index("\n  attack:") + 1
        assert r.index("  known: >-") < a
        return r[:a] + wrap(text, "    ") + r[a:]
    edit(rid, fn)

def append_attack(rid, text, style="    - >-\n", indent="      "):
    def fn(r):
        s = r.index("\n  success:") + 1
        return r[:s] + style + wrap(text, indent) + r[s:]
    edit(rid, fn)

def add_entities(rid, ids):
    def fn(r):
        m = re.search(r"^  entities: \[(.*)\]$", r, re.M)
        if m:
            return r[:m.end() - 1] + "".join(", " + x for x in ids) + r[m.end() - 1:]
        m = re.search(r"^  entities:\n((?:( +)- .*\n)+)", r, re.M)
        ind = re.match(r" +", m.group(1)).group(0)
        return r[:m.end()] + "".join(f"{ind}- {x}\n" for x in ids) + r[m.end():]
    edit(rid, fn)

def replace_in(rid, old, new):
    def fn(r):
        assert r.count(old) == 1, (rid, r.count(old), old[:60])
        return r.replace(old, new)
    edit(rid, fn)

# ------------------------------------------------------------------ op.r-premises-external
append_known("op.r-premises-external", r"""
(4 December 2026, later: the field-level late-time limit, the class clause and univalence.) The attack item
of 4 December on the double limit is met in the following form (\claimref{%s}). In each channel of the sphere
operator the stored channel pair of the Dirac field, massless or massive, has two conserved fluxes in the null
labels of the static gauge, and the part of an outgoing mode supported within the radius $2M\rho_{0}$ that is
not rigidly transported between two ingoing sheets has squared norm at most $L_{0} = \lambda^{2}(\rho_{0} - 1)
+ 2M^{2}m_{0}^{2}(\rho_{0}^{2} - 1)$ times that of the mode, for every Killing time (proved). Given the gauge
covariance of the generator field and of the stored scaling-limit theorem (hypothesis (G), which extends the
gauge hypothesis of the collapse theorem to the rotation gauge) and two hypotheses on the collapse field ((S):
the near-horizon exterior to the future of the first sheet is the vacuum field; (A): achronality of the null
pieces used), the mode on a later sheet differs in operator norm from the dilated mode on the first sheet by at
most $(L_{0} + L_{0}^{2}/2)^{1/2}$ times its norm, whatever the state; and for a gauge-invariant quasi-free
state with the Hadamard form before the collapse the two-point functions of modes scaled into the crossing, on
one sheet or on two, tend to those of the null vacuum uniformly in the Killing time, the limit of the two-time
functions satisfying the KMS relation at $2\pi/\kappa$. The per-ray hypothesis (T) is not used. This is
(H$_{E}$) for collapse holes in the scaling limit, for finitely many channels: the Killing flow, which exists
there only as the translation of the sheets, agrees with the carrier's boost on a mode at scale $\varepsilon$
to within a bound that tends to zero, and exactly on no mode. At a fixed distance from the horizon the remainder
does not decay with the Killing time and depends on the late ingoing data (argued); the bound is per channel
and grows with $|\lambda|$. Premise (H$_{E}$) is restated accordingly (version 2, scope (2)): for collapse
holes it is read on the modes scaled into the crossing and is traded for the Hadamard form, (G), (S) and (A).
\emph{The class clause.} Clause (H1) of (H$_{E}$) (gauge-invariant, quasi-free) is not an independent input:
among all states of the generators' modes, boost stationarity with the edge condition in its two-point forms
(a), (c), or with normality to the null vacuum on an interval at the edge, gives the null vacuum
(\claimref{%s}(i), (iii), (v)); on the exterior half alone the thermal two-point function does not give
quasi-freeness (clause (iv)(a)) and normality near the edge does (clause (iii)(b)). In version 2 of (H$_{E}$)
the clause is a hypothesis only inside forms (b) and (d). The edge condition is as strong as before.
\emph{Univalence.} On the generators' modes odd local elements anticommute with their boosts after the Killing
time $\kappa^{-1}\ln(b/a)$, so the Killing-time mean of an odd expectation over a time $T$ is at most
$2\|A\|\sqrt{\tau/T}$ in every state, and every state invariant under the Killing flow, and every late-time
limit, is even (\claimref{%s}; proved, no thermal input, no quasi-freeness). Premise (P) is derived so for
stationary and late-time states (\claimref{singularity.p-univalence}, version 3, given clauses (H0), (H2) of
(H$_{E}$) and clauses (W1), (W3) of the window reading), with a scoped premise for the cosmological horizon
and for a mode algebra taken alone (\claimref{%s}). On $N$ modes a permutation-invariant state gives each
Majorana element $N^{-1/2}$, so a finite system standing alone does not yield (P); there it is the even
extension, with no observable content. \emph{Still open on these routes:} (G) as a stored result; the
premise-free split of the boost computation; a bound uniform in the channel, or a proof that none holds at
fixed radius; the class clause for forms (b) and (d) (a lead, from memory and not tested: for a state whose
two-point function has the Hadamard form the truncated functions are smooth, which would make the scaling limit
quasi-free without assuming it); whether the late-time limit state of a collapse hole is normal near the
crossing; univalence on a collapse hole for every state (argued, by combining the operator bound between
sheets with the time-mean bound; two steps unchecked); the analogue of (H$_{E}$) on the cosmological horizon's
generators. All of this is transport-absent, and the success clause below is not met.
""" % (HA, HB1, SA, NS))
def fix_attack(r):
    k = r.index("      The field-level late-time limit for holes formed by collapse (4 December 2026)")
    s = r.index("\n  success:") + 1
    new = wrap(r"""
Met in the scaling limit (4 December 2026, later; \claimref{%s}): the double limit for the free Dirac field,
for modes scaled into the horizon crossing and then carried to late Killing time, in finitely many channels,
given the Hadamard form before the collapse, the gauge hypothesis (G) and the hypotheses (S), (A) on the
collapse field; the per-ray hypothesis (T) of
\claimref{synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole} is not needed. What
remains of the item: store the gauge covariance of the flux trace and of the scaling-limit theorem (hypothesis
(G), now a hypothesis of two results); split out premise-free the computation that the Killing flow is the
carrier's boost (clause (H0) of (H$_{E}$)); a bound uniform in the channel, or a proof that none holds at fixed
radius; a stored collapse field on which (S) and (A) can be checked (the Painlev\'e-Gullstrand class with a
mass function depending on time would serve this result and the boundary-tameness result alike).
""" % HA, "      ")
    return r[:k] + new + r[s:]
edit("op.r-premises-external", fix_attack)
add_entities("op.r-premises-external", [HA, HB1, SA, "singularity.p-univalence", NS])

# ------------------------------------------------------------------ op.residue-killing-weights
append_known("op.residue-killing-weights", r"""
(4 December 2026.) Given (H$_{E}$) and the window reading, the state clause of (Q) is a theorem and the weight
clause is independent of all the other hypotheses (\claimref{%s}(i), (v)). The numbers $\kappa(k + \tfrac12)$
are the relaxation rates of the exterior state, each once, with the offset equal to the boost weight (clause
(ii)). An identification of the array's real-time function with the exterior function at imaginary Killing
separation for all times gives the array's sea, not its Gibbs state (clause (iii)); the one-period
identification that version 3 of (Q) recorded as a decision is compatible with the Gibbs state and cannot be
extended beyond one period. The weight clause is the choice of a recurrence of real Killing time of length
$2\pi/\kappa$ with sign $-1$ (clause (iv); the datum is that of the stored split of (Q), the identity is new).
Premise (Q) is restated accordingly (version 4): its state clause is marked derived and its content is the
weight clause, that the phase flow of the array at Killing time $2\pi/\kappa$ acts as the grading. The
statement that one counted unit is two arrays therefore rests on that choice and on nothing else in (Q). Open:
a principle that selects the recurrence $(2\pi/\kappa, -1)$; none of (H$_{E}$), (N$_{+}$), the window reading
or the energy tests supplies it, and no datum of the wall at the exceptional set fixes the weights in units of
$\kappa$ (argued: the wall data there are those of the Schwarzschild field for every cosmological constant,
while the surface gravity changes with it). The count unit is still not derived.
""" % HB2)
add_entities("op.residue-killing-weights", [HB2])

# ------------------------------------------------------------------ op.helicity-per-boundary-mode
append_known("op.helicity-per-boundary-mode", r"""
(4 December 2026.) The condition of the statement, Premise (Q) version 3, is since version 4 of that premise
its weight clause alone, the state clause being derived given (H$_{E}$) and the window reading
(\claimref{%s}); the count of two arrays per registered mode rests on the weight clause and on nothing else in
(Q). For a hole formed by collapse the window reading applies in the limit of modes scaled into the crossing,
and at a fixed distance from the horizon the occupation of a window mode need not be the Fermi value (argued
in that result and in \claimref{%s}).
""" % (HB2, HA))
add_entities("op.helicity-per-boundary-mode", [HB2])

# ------------------------------------------------------------------ op.hypothesis-s
append_known("op.hypothesis-s", r"""
(4 December 2026.) The spin route is closed. The slot operators carry no half-integer rotation or boost weight
in the store's construction: inside the composite's floor they commute with every rotor of the base (weight
zero), with a spectator generator they have that vector's weights, and since the rotor of the turn by $2\pi$ is
$-1$ its adjoint action is trivial, so no operator on which the rotors act by conjugation has half-integer
weight (a half-integer weight of an operator needs an automorphism that is not that conjugation, and the store
gives the slot operators none); the grading for which the slot and pair operators are odd is conjugation by
the floor's pseudoscalar, which no rotor of the base implements. With every state of the composite space read
as a Weyl component (a named reading), slot creation commutes with the turn by $2\pi$ in any realisation (if it
did not, eight of the sixteen components of the particle half, or the whole conjugate half, would be fields of
integer spin). The one-doublet and three-doublet slot modules pass every field-level condition alike (anomaly
freedom in the sense of the four conditions of the stored Fact, the counts unchanged with the cubic colour
condition), so no spin-statistics argument for the fields replaces clause (G) or the Fock clause
(\claimref{%s}). The slot statistics remains a consequence of (G) and CPT closure.
""" % SB)
append_attack("op.hypothesis-s", "Not through spin: see the entry of 4 December 2026 under known.", style="  - >-\n", indent="    ")
add_entities("op.hypothesis-s", [SB])

# ------------------------------------------------------------------ op.qft-non-abelian-gauge-fields
append_known("op.qft-non-abelian-gauge-fields", r"""
(4 December 2026.) The Krein premise is split (version 4 of \claimref{%s}). \emph{Free fields.} The form of
its clauses (K1) and (K2) is forced: given covariance, a one-quantum form of the potential on the null cone is
$\alpha\,u\cdot w + \beta\,(k\cdot u)(k\cdot w)$; agreement with the energy form of the stored null modes (the
stress of $f = k\varepsilon$ is $-Q(\varepsilon)(k\cdot a)k$) gives $\alpha = -1$; the part along $k$ is
removed by a covariant shear that changes no field strength; and exactness of the pure-gauge direction for a
self-adjoint nilpotent charge on the fewest odd modes forces one ghost pair with pairing one and the stored
free charge, up to a unique isomorphism (the carriers, palatial polynomials and tower floors, are chosen and
not derived). The cohomology at every number of quanta is then isometric to the stored positive photon Fock
space with the energy form, for any finite set of nonzero null momenta and colours (\claimref{%s}).
\emph{Ghosts.} For free gauge fields the subsidiary condition on the polarisations alone gives the same
positive physical space as the cohomology, so the ghost pair is a presentation there (forced once gauge
exactness is asked for, a presentation without it); the second-quantised charge is nilpotent only with
anticommuting ghost quanta, at order zero in the coupling; at second order in a non-abelian coupling, in the
covariant description and under the standard tree rules of scalar matter (a hypothesis, not a stored result),
the two-quantum tree vector of a scalar line leaves the subsidiary subspace by $P\cdot k_{2}/q^{2}$ and is
closed for the free charge only with ghost-pair components of that size, its norm then being the transverse
sum (one tree channel; \claimref{%s}). \emph{Positivity.} The physical space has signature $(p - r, q - r)$,
$r$ the rank of the charge into ghost number zero; for any nilpotent self-adjoint formal deformation of the
free charge, the form not depending on the coupling, it stays positive in the sense of formal series (a
statement about the series of approximations, not about its sum), so the interacting item is the existence of
that charge; a degenerate ghost matrix and zero momentum are exact models with negative-norm physical states
(\claimref{%s}). What remains of the premise is the interacting charge (existence of a nilpotent
Krein-self-adjoint charge to each order, commuting with the scattering operator), covariant propagators inside
loops, and the regulator clause. The self-adjoint-charge result, the quartet-homotopy result and the
interacting spin-statistics result of causal perturbation theory no longer assume the premise. Standard
physics in the store's language; transport-absent.
""" % (KF, KA, KBG, KBR))
replace_in("op.qft-non-abelian-gauge-fields",
    'and positivity of its physical space under Kugo and Ojima\'s hypotheses."',
    'and positivity of its physical space under Kugo and Ojima\'s hypotheses. Reworded 4 December 2026: the item is the existence of a nilpotent Krein-self-adjoint charge to each order (renormalisation, the Slavnov-Taylor identities, absence of an anomaly) and its commuting with the scattering operator; given that, positivity follows in the sense of formal series from the free result (' + KBR + ', clause (iii)), so positivity is no longer a separate task at that level."')
append_attack("op.qft-non-abelian-gauge-fields", r"""
The abelian covariant propagator inside loops as a theorem (4 December 2026): the Coulomb-gauge and covariant
propagators differ by terms along the momentum, which drop by the Ward identity; a stored proof would remove
the Krein premise from the electrodynamics results.
""")
append_attack("op.qft-non-abelian-gauge-fields", r"""
The tree rules of scalar matter in the spacetime algebra (4 December 2026): derive the emission vertex, the
contact term and the cubic self-coupling used as a hypothesis in clause (iv) of \claimref{%s}, so that the
clause can pin them.
""" % KBG)
add_entities("op.qft-non-abelian-gauge-fields", [KA, KBG, KBR])

# ------------------------------------------------------------------ op.qft-loops-and-renormalisation
replace_in("op.qft-loops-and-renormalisation",
    "the content left is that the unphysical modes are quantised with the indefinite form.\"",
    "the content left was that the unphysical modes are quantised with the indefinite form. Answered in part 4 December 2026: for free fields the form is forced by covariance, gauge exactness and the stored photon's energy (" + KA + "), and the premise is narrowed at its version 4; the content left is the interacting charge, covariant propagators inside loops, and the regulator clause.\"")
append_known("op.qft-loops-and-renormalisation", r"""
(4 December 2026.) The Krein premise under which the loop results hold is narrower since its version 4
(\claimref{%s}): the free clauses are cited as proved (\claimref{%s}), and what the loop results assume is
the existence of the interacting charge to each order, the use of covariant propagators and ghost loops inside
loops, and, where Pauli-Villars fields are used, the regulator clause. For electrodynamics the first two would
follow from a stored proof that the covariant and Coulomb-gauge propagators agree inside loops by the Ward
identity (an attack item of op.qft-non-abelian-gauge-fields), or from an import of the causal construction of
the interacting charge; neither is done.
""" % (KF, KA))
add_entities("op.qft-loops-and-renormalisation", [KA])

# ------------------------------------------------------------------ op.curvature-coupling-across-subjects
append_known("op.curvature-coupling-across-subjects", r"""
(4 December 2026, on the gauge parameter.) The statements above that the gauge parameter is fixed at one by
clause (K1) of the Krein premise are to be read as a convention. With the split of the premise (version 4)
clause (K1) is the free one-quantum form, which covariance and the photon's energy force only up to a shear
along the momentum; the parameter of that shear is not identified with the gauge parameter of the covariant
gauges, and neither covariance nor positivity of the physical space fixes the gauge parameter
(\claimref{%s}, \claimref{%s}). Gauge parameter one is kept as a stated convention of the description, and the
weight $-4$ per gauge vector is the value at that convention. The zeros of $B$ in the gauge parameter stay
inadmissible, for the reason that they depend on a convention, not because clause (K1) forces the parameter.
No number in this record changes.
""" % (KA, KBR))

# ------------------------------------------------------------------ the tameness records (proposed by the tameness pass)
replace_in("op.kerr-ring",
    "and no completion\n      statement applies, the Kerr cometric not degenerating at the ring.",
    "and no completion\n      statement applies, the Kerr cometric not degenerating at the ring.\n" + wrap(r"""
(Qualified, 4 December 2026.) That sentence is about the cometric as it stands, and it depends on the profile:
in the class of diagonal rescalings of the smooth null frame on the double cover there are two regimes, the
nondegenerate one with weights $(\tfrac12, -\tfrac12, 0, 0)$
(\claimref{synthesis.kerr-ring-blow-up-forced-cover-fixed-order}) and a corank-one one with weights
$(\tfrac12, 0, 0, 0)$, in which the two open annuli $\cos\psi \neq 0$ of the exceptional set are
boundary-tame, and tame on the double, counted in $\rho$, of Schwarzschild type with mass $M\cos\psi$ on one
sheet and of negative-mass type on the other, joined at faces $\cos\psi = 0$ of corank two (\claimref{%s}). So
the ring is not a tame wall (Definition \claimref{sheaf.tameness}, scope), and it is not free of degeneration
either.
""" % KERR, "      ").rstrip("\n"))
append_known("op.kerr-ring", r"""
(4 December 2026.) Open after the corank-one profile: whether the degeneration sheaf and the one-sided
completion of the two annuli extend over the faces, where the dying entry $-\rho/\sigma$ is unbounded and
changes sign; whether the deck transformation, which exchanges the annuli and the two wall types, is the
gluing datum; weights depending on $\psi$.
""")
add_entities("op.kerr-ring", [KERR])
QUAL = (" (Qualified, 4 December 2026: true of the cometric as it stands and of the nondegenerate profile; in the corank-one "
        "profile the exceptional set carries two boundary-tame annuli joined at corank-two faces, \\claimref{" + KERR + "}. "
        "The negative answer on the winding number is not affected.)")
def eig(r):
    a = "No completion statement applies, because the Kerr cometric does not degenerate at the ring."
    b = "No completion statement applies, since the\n      Kerr cometric does not degenerate at the ring."
    assert r.count(a) == 1 and r.count(b) == 1
    r = r.replace(a, a + "\n" + wrap(QUAL, "    ").rstrip("\n"))
    r = r.replace(b, b + "\n" + wrap(QUAL, "      ").rstrip("\n"))
    return r
edit("op.eigenbundle-class-of-degenerations", eig)

NEW = r"""- id: op.charged-centre
  title: "The charged centre: which function counts the order, and which wall it is"
  area: walls
  kind: research
  difficulty: substantial
  status: open
  source: "The tameness results and Leon's decision of 4 December 2026 (tameness a definition; the charged centre counted in the background radius is outside it)"
  statement: >-
    At the centre of a static spherical gauge field with charge parameter $q \neq 0$ the unweighted
    Killing-time entry of the cometric is of order two in the background radius $r$, so the centre is not
    a tame corank-one degeneration counted in $r$ (Definition \claimref{sheaf.tameness}, scope). Counted
    in the dying entry itself the same module is first order, with quotient signature $(0,3)$ and far
    side $(0,4)$, a wall of another type than the neutral centre's $(1,2)$ and $(2,2)$
    (\claimref{%s}).
    Decide whether that wall is admitted as a wall of the series, and by what selection.
  why: >-
    The tame-wall theorems are applied at neutral centres only. No stored result applies one at a charged
    centre, and the rule for the counting function decides whether any can.
  known: >-
    (4 December 2026.) Order two counted in $r$, determinant $-r^{2}$; first order counted in the dying
    entry, type $(0,3)\,|\,(0,4)$; within frames whose angular generators are a pure power of the collar
    coordinate no coordinate makes the unweighted profile first order when $Mq \neq 0$; no
    Painlev\'e-Gullstrand gauge exists there; the exceptional weights are $(-\tfrac12, \tfrac12,
    \tfrac12)$, off the Kasner variety (all in the result cited in the statement). The charge is a
    parameter of the field; no electromagnetic field is treated.
  attack:
    - >-
      The weighted limit of the rotation-gauge field at a charged centre and its residue relations (the
      analogue of $\sum p = \sum p^{2} = 1$ with the Maxwell stress as source).
    - >-
      Whether a principle replacing rain-boundedness selects the module in which the centre is first
      order, and whether the wall of type $(0,3)\,|\,(0,4)$ has a completion with the stated far side.
  success: >-
    A stored result that either admits the charged centre as a wall of a stated type with its completion,
    or shows that no selection principle of the series reaches it.
  entities:
    - %s
    - sheaf.tameness
  added: '2026-12-04'
""" % (CH, CH)
assert "op.charged-centre" not in t
if not t.endswith("\n"): t += "\n"
t += NEW

for bad in ("—", "honest", "load-bearing"):
    assert t.count(bad) == ORIG.count(bad), bad
d = yaml.safe_load(t)
assert len(d) == len(yaml.safe_load(ORIG)) + 1
ids = [r["id"] for r in d]; assert len(ids) == len(set(ids))
open(PATH, "w", encoding="utf-8").write(t)
print("records:", len(d), "bytes", len(ORIG), "->", len(t))
for r in d:
    if r["id"] in ("op.hypothesis-s", "op.charged-centre", "op.r-premises-external"):
        print(r["id"], "attack items:", len(r["attack"]), "entities:", len(r["entities"]), "| known tail:", r["known"][-160:])
