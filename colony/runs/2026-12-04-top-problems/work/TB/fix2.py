d='store/claims/synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces/'
TA=r'\claimref{synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class}'
t=open(d+'entity.md').read()
def rep(old,new):
    global t
    assert old in t, old[:70]
    t=t.replace(old,new)
# fix 2 + 6: clause (ii)
rep("there the degeneration at the exceptional set is a tame corank-one degeneration (Hypotheses \\claimref{sheaf.tameness}, in the reading of Theorem \\claimref{sheaf.schwarzschild-degeneration-boundary-tame}: entries smooth in $u$, first order in the defining function $\\rho$), with radical",
    "there the degeneration at the exceptional set is boundary-tame, and tame on the double (Hypotheses \\claimref{sheaf.tameness}; the words are those of Theorem "+TA+", whose Setting (B) and hypothesis (X) hold on each open annulus with $s = \\rho$), in this precise sense: a frame of the module, with transition smooth in $u$ and invertible at $u = 0$, has a Gram matrix smooth in $\\rho$ whose determinant has a simple zero in $\\rho$. This is the situation at the stored Schwarzschild centre (Theorem \\claimref{sheaf.schwarzschild-degeneration-boundary-tame}). The radical is")
rep("The radical is spanned by the principal null covector","The radical is spanned by the principal null covector") if False else None
rep("The radical is spanned by","The radical is spanned by") if False else None
t=t.replace("The radical is spanned by the principal null covector $\\ell^{*}$ and dying entry","The radical is spanned by the principal null covector $\\ell^{*}$, and the dying entry is") if "The radical is spanned by the principal null covector $\\ell^{*}$ and dying entry" in t else t
# fix 3 + one-sided + L7 in (iii)
rep("the determinant criterion of Theorem \\claimref{synthesis.tameness-splits-regularity-and-order}(1) needs entries smooth in the function in which the zero is counted, and on the faces no frame of the module has entries smooth in $\\rho$.",
    "the determinant criterion of Theorem \\claimref{synthesis.tameness-splits-regularity-and-order}(1), used here in its one-sided form, needs entries smooth in the function in which the zero is counted, and on the faces no frame of the module has entries smooth in $\\rho$. So entries smooth in $u$ together with a first-order zero of the determinant in $\\rho$ do not give tameness, and the smoothness clause of Setting (B) of Theorem "+TA+" cannot be dropped from its clause (1); the faces are the example. At $M = 0$ (flat spacetime) $\\sigma$ vanishes identically and the profile $(\\tfrac12, 0, 0, 0)$ has corank two on the whole exceptional set, with the same determinant $-\\rho$: the determinant is an identity of the weights, and the field enters through $\\sigma$ alone. The corank-one degeneration on the annuli is present because of the pulse; the faces are where the weighted frame is left without it.")
# fix 5 in formal (iv) already says "first order in rho"; add counted
rep("whose Schur complement on the radical vanishes at first order in $\\rho$ exists","whose Schur complement on the radical vanishes at first order, counted in $\\rho$, exists")
# fix 1 closing sentence
rep("as in those theorems.\n\n## technical","as in those theorems. The two stored Kerr-ring theorems are recorded in the graph as holding given sheaf.tameness, through interior.unipotency-across-kerr-family, interior.gauge-trajectory-unipotent-ray and singularity.type-n-only-type-n (which pins the one-sided completion and the localised transport); no clause here uses a tame wall.\n\n## technical")
# technical
rep("diagonalises it to $\\operatorname{diag}(\\sigma, -\\rho/\\sigma, -1, -1)$: a tame corank-one degeneration at $\\rho = 0$, in the reading used at the Schwarzschild centre, whose radical",
    "diagonalises it to $\\operatorname{diag}(\\sigma, -\\rho/\\sigma, -1, -1)$, a Gram matrix smooth in $\\rho$ with a simple zero of the determinant: the degeneration at $\\rho = 0$ is boundary-tame, and tame on the double, as at the Schwarzschild centre, and its radical")
rep("The weights are forced: keeping the pulse,","At flat spacetime the same weights give corank two everywhere, with the same determinant, so the determinant alone says nothing; the field enters through $\\sigma$. The weights are forced, the order being counted in $\\rho$: keeping the pulse,")
# lay (fix 4)
rep("holds only at a different magnification and is corrected by this result.","holds at one magnification and not at the one used for the non-rotating hole.")
# one-liner
rep("off the faces $\\cos\\psi = 0$ it is a tame corank-one degeneration with radical","off the faces $\\cos\\psi = 0$ it is boundary-tame, and tame on the double (a frame of the module has a Gram smooth in $\\rho$ with a simple zero of the determinant), with radical")
# note
rep("""This corrects, for the corank-one profile, the argued
    sentence in the records of op.kerr-ring and op.eigenbundle-class-of-degenerations that the Kerr cometric
    does not degenerate at the ring: that sentence holds in the nondegenerate profile of the stored theorem
    and not in this one.""",
"""This qualifies the argued sentence in the records of op.kerr-ring and
    op.eigenbundle-class-of-degenerations that the Kerr cometric does not degenerate at the ring: the sentence
    is about the cometric as it stands (determinant that of the flat product), which is equally true of the
    Schwarzschild cometric in the null gauge; degeneration is a property of a weighted module, and the
    sentence holds in the nondegenerate profile of the stored theorem and not in this one.""")
rep("""Premises: the two Kerr-ring premises carry sheaf.tameness in their past cone through
    interior.unipotency-across-kerr-family and its premise interior.gauge-trajectory-unipotent-ray; that
    inheritance is through an edge, and neither the algebra of the null gauge field nor anything here uses a
    tame wall.""",
"""Premises: the two Kerr-ring premises carry sheaf.tameness in their past cone, so the graph shows this
    result as holding given it. The path is interior.unipotency-across-kerr-family ->
    interior.gauge-trajectory-unipotent-ray -> singularity.type-n-only-type-n, which pins
    sheaf.one-sided-completion and sheaf.localised-transport; the edge that imports the premise is
    interior.gauge-trajectory-unipotent-ray -> singularity.type-n-only-type-n. That inheritance is through an
    edge, and neither the algebra of the null gauge field nor anything here uses a tame wall; unpinning is not
    possible without re-deriving H on the cover. The doubling result filed alongside
    (synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class) is cited in
    clauses (ii) and (iii) for the words boundary-tame and tame on the double and for the necessity of its
    smoothness clause; it is not a premise.""")
rep("""(2) whether the
    edge from interior.unipotency-across-kerr-family to interior.gauge-trajectory-unipotent-ray, which makes
    every Kerr result hold given tameness, is wanted (its clauses are identities of a null vector); (3)
    whether the first-order condition at a boundary is to be stated once for the store as first order in the
    defining function with entries smooth in its square root, the reading used at the Schwarzschild centre and
    here.""",
"""(2) whether the
    edge from interior.gauge-trajectory-unipotent-ray to singularity.type-n-only-type-n, which makes every
    Kerr result hold given tameness, is wanted (moot if sheaf.tameness is re-kinded as a definition); (3)
    how the first-order condition at a boundary is to be stated once for the store. The reading that holds
    on the annuli and at the Schwarzschild centre is: some frame of the module, with transition smooth in the
    square root of the counting function and invertible at the boundary, has a Gram smooth in the counting
    function with a simple zero of the determinant. The weaker reading (entries smooth in the square root,
    determinant of first order in the counting function) is NOT to be adopted: the faces pass it with corank
    two. Which function counts (here rho; for a_l = 1/2 the same pattern holds one level up, first order in
    rho^2 on a different module) is the convention the store has to fix.""")
open(d+'entity.md','w').write(t)
p=open(d+'proof-main.tex').read()
old="so (T1)-(T3) hold there by Theorem \\claimref{synthesis.tameness-splits-regularity-and-order}(1)."
assert old in p
p=p.replace(old,"so (T1)-(T3) hold there for this two-sided Gram by Theorem \\claimref{synthesis.tameness-splits-regularity-and-order}(1), and the datum on $\\rho \\geq 0$ is boundary-tame; $\\kappa_{1}$ and $\\ell'$ are a frame of the module, the transition being smooth in $u$ with determinant one.")
old="This does not contradict that theorem, whose proof differentiates the entries:"
assert old in p
p=p.replace(old,"This does not contradict that theorem, whose proof differentiates the entries (it is used here in its one-sided form; Jacobi's formula holds for one-sided derivatives):")
old="So near the faces no frame of the module has entries smooth in $\\rho$."
assert old in p
p=p.replace(old,old+" At $M = 0$, $\\sigma = 0$ at every point and the block is $\\begin{psmallmatrix} 0 & u \\\\ u & 0\\end{psmallmatrix}$ over the whole exceptional set: corank two at $u = 0$, determinant $-\\rho$ (the case $\\sigma = 0$ of \\texttt{check\\_corank\\_two\\_on\\_the\\_faces}).")
old="of first order in $\\rho$ exactly for $a_{\\ell} = 0$."
assert old in p
p=p.replace(old,old+" The order is counted in $\\rho$: for $a_{\\ell} = \\tfrac12$ the block has entries smooth in $\\rho$ and Schur complement $-\\rho^{2}/\\sigma$, of first order in $\\rho^{2}$, the same pattern one level up on a different module.")
open(d+'proof-main.tex','w').write(p)
