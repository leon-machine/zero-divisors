d='/home/claude/zero-divisors/store/claims/synthesis.position-vector-eigenbundle-class-by-codimension-clock-and-pseudoscalar-trace/'
e=open(d+'entity.md').read()
def rep(a,b):
    global e
    assert e.count(a)==1, (e.count(a), a[:70])
    e=e.replace(a,b)
# 1. ledger, technical level
rep(r"Ledger: transport-convenient. The mathematics is classical (the real K-theory of spheres through Clifford modules; prior art from memory: Bott 1959, Atiyah, Bott and Shapiro 1964), proved here in the store's terms with no import, and read on the series' object: division by a vector fails at the zero divisor $x = 0$, and whether that failure can be repaired by adjoining flat directions with a fixed form is decided by the codimension on the clock, and for $m \equiv 1 \pmod 4$ by the trace of the pseudoscalar.",
    r"Ledger: transport-absent in its proof and its mathematics, which are classical (the real K-theory of spheres through Clifford modules and the winding number of a map of an odd sphere; prior art: Bott 1959, Atiyah, Bott and Shapiro 1964) and use no step of the transport; nothing here is new mathematics, what is new is a proof inside the store with no import. Transport-convenient only in its use: the family is the position vector at its zero divisor $x = 0$, and whether the failure of division there can be repaired by adjoining flat directions with a fixed form is decided by the codimension on the clock, and for $m \equiv 1 \pmod 4$ by the trace of the pseudoscalar.")
# 1. ledger, note
rep("cite clause (9) here, and for m = 0 mod 4 clause (3) removes the need for the classification. Ledger:\n    transport-convenient.",
    "cite clause (9) here, and for m = 0 mod 4 clause (3) removes the need for the classification. Ledger:\n    transport-absent in its proof and its mathematics; transport-convenient only in its use (the family is the\n    position vector at its zero divisor).")
# 2. lay
rep("This result settles it for all dimensions but one family.", "This result settles it for all dimensions but one family. The answer is classical; what is new here is a proof inside the collection.")
# 3. Reading
rep(r"\emph{Reading.} The stored clock of period eight governs the class through two adjacent positions:", r"\emph{Reading.} In the cases decided, the stored clock of period eight governs the class through two adjacent positions:")
# bridge sentence, end of Reading
a=r"that result is not used, the invariance being proved in (8)."
rep(a, a+r" The eigenbundle of (10) for $m = 3$ on the least module is the bundle that \claimref{synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form} takes as the negative eigenbundle of the form induced on one of its two walls over $L(4,1) \times S^{2}$, where it changes the rung count; the bundles of (9) over the four-sphere give candidate walls of the same kind over $L(4,1) \times S^{4}$, which are not decided. That result is not a premise here.")
# FIXROUND rule: name the unstored standard theorem where the clause rests on it
rep(r"(b) If $G_{+}(M) \oplus \underline{\R}^{c}$ has a continuous frame for some $c \geq 0$, then $\tr_{M}I = 0$.",
    r"(b) If $G_{+}(M) \oplus \underline{\R}^{c}$ has a continuous frame for some $c \geq 0$, then $\tr_{M}I = 0$ (for $m \geq 5$ through (8b), so given Stokes' theorem on the sphere as there).")
rep(r"(an integral of $\tr(\gamma^{-1}d\gamma)^{m-2}$, invariant under continuous homotopy)", r"(an integral of $\tr(\gamma^{-1}d\gamma)^{m-2}$, invariant under continuous homotopy; Stokes' theorem on a sphere is used as standard calculus, not stored)")
open(d+'entity.md','w').write(e)
print('ok')
