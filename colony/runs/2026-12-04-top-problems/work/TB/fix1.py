import re
d='store/claims/synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order/'
TA=r'\claimref{synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class}'
t=open(d+'entity.md').read()
def rep(old,new,s=None,count=1):
    global t
    assert t.count(old)>=1,(old[:60])
    t=t.replace(old,new)
rep("title: 'Order of the central wall in the Killing profile: charge makes it second order'",
    "title: 'Order of the central wall counted in the background radius: two at a charged centre'")
rep("- kind: check\n  ref: check.py::check_reparametrisation_instance",
    "- kind: check\n  ref: check.py::check_reparametrisation_instance\n- kind: check\n  ref: check.py::check_counted_in_the_dying_entry_the_same_module_is_first_order")
# ---- note
rep("""it did not fire, they give (0,3) and (0,4). What was weaker than a naive reading: a charged centre is NOT
    outside tameness in every module, since the module with the unbounded generator r^{-1/2} dt_S is a tame
    corank-one degeneration (clause (iii)); what fails is tameness in the profile in which the stored
    Schwarzschild results are proved, and for M Q != 0 no change of collar coordinate repairs it (clause
    (iv)).""",
"""it did not fire, they give (0,3) and (0,4). What was weaker than a naive reading, the second point found
    in review: a charged centre is NOT outside tameness. The module with the unbounded generator r^{-1/2} dt_S
    is boundary-tame counted in r (clause (iii)); and the unweighted module itself, on the frame with the unit
    radial covector, has the Gram diag(-1, x, -1, -1) with x = r^2 / N the dying entry: boundary-tame counted
    in x, of type (0,3) and (0,4) (clause (iv')). What fails is tameness with the background radius as the
    counting function. Clause (iv) is a statement about frames whose angular generators are a pure power of
    the collar coordinate, and about nothing wider. The order of a boundary degeneration is relative to the
    function in which it is counted, and the store counts in r at the Schwarzschild centre; which function
    counts is a convention the store has to fix (decision (2)).""")
rep("""(the second rests on tameness, this result does not).""",
"""(the second rests on tameness, this result does not). The doubling result filed alongside
    (synthesis.boundary-tame-degenerations-double-to-tame-walls-and-the-painleve-gullstrand-class) is cited in
    clauses (ii), (iii) and (iv') for the words boundary-tame and tame on the double; it is not a premise, and
    the far-side signatures stated here are those of the rational continuation, computed directly. The
    parameter q enters only through H; no electromagnetic field appears in the entity.""")
rep("""(2) whether the stored Schwarzschild theorem
    and the forcing theorem are to say that their first order is first order in the background radial
    coordinate with the Killing-time covector unweighted, the two conditions that fail together here; (3)""",
"""(2), the main one: which function counts the order of a boundary degeneration (the background radius,
    the dying entry itself, or any function in which some frame of the module has a smooth Gram), and
    whether the stored Schwarzschild theorem and the forcing theorem are to say that their first order is
    counted in the background radial coordinate; with the first rule a charged centre is of order two, with
    the other two it is boundary-tame of type (0,3) and (0,4); (3)""")
# ---- formal
rep("the determinant is $-r$ for every $M \\neq 0$ and every $\\Lambda$, and the degeneration is a tame corank-one degeneration (Hypotheses \\claimref{sheaf.tameness}) with radical spanned by $\\dtS$.",
    "the determinant is $-r$ for every $M \\neq 0$ and every $\\Lambda$, and the degeneration is boundary-tame, and tame on the double (its rational continuation to $r < 0$ is a tame corank-one degeneration, Hypotheses \\claimref{sheaf.tameness}; the words are those of Theorem "+TA+"), with radical spanned by $\\dtS$.")
rep("(T1) and (T2) hold, with radical spanned by $\\dtS$, and (T3) fails: the transversality datum",
    "(T1) and (T2) hold, with radical spanned by $\\dtS$, and (T3) fails for the defining function $r$: the transversality datum")
rep("The signature is $(1,3)$ on both sides of $r = 0$.",
    "The signature is $(1,3)$ on both sides of $r = 0$ in this continuation. The order two is an order in $r$; clause (iv') counts the same entry in another function.")
rep("\\emph{(First order at a charged centre changes the profile and the type.)}",
    "\\emph{(First order in $r$ at a charged centre: the weight $-\\tfrac12$, and another type.)}")
rep("whose second generator is unbounded at $E$ as a covector, the degeneration is tame. Its dying entry",
    "whose second generator is unbounded at $E$ as a covector, the degeneration is boundary-tame, and tame on the double. Its dying entry")
rep("\\emph{(No collar coordinate repairs the unweighted profile when $Mq \\neq 0$.)}",
    "\\emph{(No collar coordinate with pure-power angular weights repairs the unweighted profile when $Mq \\neq 0$.)}")
rep("of determinant $-4x$.\n",
    "of determinant $-4x$. The restriction to angular generators $x^{c}d\\theta$ with $c$ constant is essential: clause (iv').\n"
    "\\item[(iv')] \\emph{(Counted in the dying entry, the unweighted module is first order.)} Let $q \\neq 0$, any $M$ and $\\Lambda$, and put $x := r^{2}/N(r) = G(\\dtS, \\dtS)$, an increasing function of $r$ near $r = 0$ ($dx/dr = r\\,(2q - 2Mr + \\tfrac{2\\Lambda}{3}r^{4})/N^{2}$). On the frame $(r\\,dr/\\sqrt{N},\\ \\dtS,\\ \\mu_{1},\\ \\mu_{2})$, the unit radial covector, the Killing-time covector unweighted and the unit angular covectors, the Gram is\n"
    "\\[\n\\operatorname{diag}(-1,\\ x,\\ -1,\\ -1), \\qquad \\text{of determinant } -x,\n\\]\n"
    "smooth and of first order in $x$. The transition from the frame $(r\\,dr, \\dtS, \\mu_{1}, \\mu_{2})$ of (ii)(b) is $\\operatorname{diag}(N^{-1/2}, 1, 1, 1)$, smooth and invertible in $r$ near $r = 0$, so this is a frame of the same module; and $y = r/\\sqrt{N}$ is a smooth coordinate equivalent to $r$, with $x = y^{2}$. So in the reading in which the stored Schwarzschild centre is tame (coefficients smooth in $u = \\sqrt{r}$, Gram smooth and of first order in $r = u^{2}$), with $y$ for $u$ and $x$ for $r$, the charged centre in the unweighted Killing profile is boundary-tame, and tame on the double (Setting (B), hypothesis (X) and boundary-tameness of Theorem "+TA+" hold with $s = x$), with radical $\\dtS$, quotient signature $(0,3)$ and far side $(0,4)$. Clause (iv) is not contradicted: here $r\\,d\\theta = x^{1/2}\\sqrt{N}\\,d\\theta$, a pure power of $x$ times a unit smooth in $x^{1/2}$ and, when $M \\neq 0$, not in $x$.\n")
rep("All six clauses are proved;","All seven clauses are proved;")
# ---- technical
i=t.index('## technical'); j=t.index('## lay'); k=t.index('## one-liner')
tech=r'''## technical
Take the static spherical gravitational fields on flat spacetime in the null gauge, $\hb(a) = a + H\,(a \cdot k)\,k$ with $k = e_{t} - e_{r}$ null and $2H = (2Mr - q + \tfrac{\Lambda}{3}r^{4})/r^{2}$; $M$ is the mass, $q$ the parameter that the classical reading calls the square of the charge, $\Lambda$ the cosmological constant. The derived cometric is $a \cdot b + 2H\,(a \cdot k)(b \cdot k)$, of determinant $-1$ on the coordinate coframe at every $r > 0$, and on the frame of $dr$, the Killing-time covector $\dtS$ and the unit angular covectors it is $\operatorname{diag}(-f, 1/f, -1, -1)$ with $f = N/r^{2}$, $N = q - 2Mr + r^{2} - \tfrac{\Lambda}{3}r^{4}$. Run the stored forcing protocol at the centre: rescale $dr$ and $\dtS$ by powers of the background radial coordinate $r$ and ask for a finite limit with the Killing-time entry dying at first order, the order being counted in $r$.

Counted in $r$, everything is decided by the order $n$ of $N$ at $r = 0$, which is $0$ at a charged centre, $1$ at a neutral massive one and $2$ at an empty one. The radial weight is forced to be $1 - n/2$, and with the Killing-time covector unweighted its entry vanishes to order exactly $2 - n$ in $r$, the determinant being $-r^{2-n}$. A neutral massive centre is boundary-tame, and tame on the double, for every $\Lambda$ and either sign of the mass, with the Schwarzschild type (quotient form of signature $(1,2)$, far side $(2,2)$) for positive mass. A charged centre has corank one with radical the Killing-time covector, and its unweighted Killing-time entry is of order two in the background radial coordinate $r$ (determinant $-r^{2}$, signature $(1,3)$ on both sides in $r$). An empty centre does not degenerate. Counted in $r$, the Killing-time entry at a charged centre is of first order for the weight $-\tfrac12$ on the Killing-time covector, an unbounded rescaling.

Counted in $x = r^{2}/N$, the entry itself, the same unweighted module has the Gram $\operatorname{diag}(-1, x, -1, -1)$ on the frame with the unit radial covector: first order, boundary-tame and tame on the double, with quotient signature $(0,3)$ and far side $(0,4)$, where a neutral centre of positive mass has $(1,2)$ and $(2,2)$. Within frames whose angular generators are $x^{c}d\theta$ no coordinate does this when $Mq \neq 0$, because $N$ contains the odd term $-2Mr$; for $M = 0 \neq q$ the coordinate $r^{2}$ does. So the order of the wall is relative to the function in which it is counted, and what is independent of that choice is the type of the wall: at a charged centre the dying direction is timelike on the physical side. No static time label of unit lapse exists near a charged centre, so the Painlev\'e-Gullstrand gauge of the stored Schwarzschild theorem does not exist there. The weights of the nondegenerate limit are $(1, -1, 1)$, in proper distance the exponents $(-\tfrac12, \tfrac12, \tfrac12)$, which satisfy neither Kasner relation, and the wall is timelike.

'''
lay=r'''## lay
At the centre of a black hole without charge, one direction of the geometry loses its length in the gentlest possible way, at a linear rate. The series calls such a place a tame wall, and many of its results are proved for tame walls. That was established for the simplest black hole only. This result asks what happens at the centre when the field has the form of a charged hole (charge enters here only as a number in the field; no electric field is treated) or sits in a universe with a cosmological constant.

A cosmological constant changes nothing: the centre is still a tame wall, of the same kind. With charge the answer depends on what the rate is measured against. Measured against the radial coordinate the series uses, the rate is quadratic. Measured against the dying length itself it is a tame wall of a different kind: the direction that dies is a time direction where before it was a space direction, and what lies formally beyond the wall has four space directions and no time.

Two further signs that the charged centre is a different object: without a cosmological constant, nothing in free fall with the energy of a body at rest far away can reach it, so the falling observers used to describe the uncharged centre do not exist there; and the rates at which its directions stretch and shrink do not obey the two rules that hold at an uncharged centre.

No result of the series is applied at a charged centre, so nothing already stored is affected. The result shows that the series needs one rule for what the rate of a wall is measured against.

'''
one=r'''## one-liner
For the static spherical gauge field $\hb(a) = a + H\,(a \cdot k)\,k$, $2H = (2Mr - q + \tfrac{\Lambda}{3}r^{4})/r^{2}$, the unweighted Killing-time entry of the cometric vanishes at the centre to order exactly $2 - n$ in the background radial coordinate $r$, $n$ the order of $N = q - 2Mr + r^{2} - \tfrac{\Lambda}{3}r^{4}$ at $r = 0$: a neutral massive centre is boundary-tame for every $\Lambda$; a charged centre has corank one and its unweighted Killing-time entry is of order two in $r$ (determinant $-r^{2}$, signature $(1,3)$ on both sides in $r$). Counted in $x = r^{2}/N$, the entry itself, the same module has the Gram $\operatorname{diag}(-1, x, -1, -1)$: first order, with quotient signature $(0,3)$ and far side $(0,4)$, where a neutral centre of positive mass has $(1,2)$ and $(2,2)$. Within frames whose angular generators are $x^{c}d\theta$ no coordinate does this when $Mq \neq 0$.
'''
t=t[:i]+tech+lay+one
open(d+'entity.md','w').write(t)
# ---- proof
p=open(d+'proof-main.tex').read()
old="\\emph{Clause (v).}"
new=("\\emph{Clause (iv').} $x = r^{2}/N$ has $dx/dr = (2rN - r^{2}N')/N^{2}$ and $2N - rN' = 2q - 2Mr + \\tfrac{2\\Lambda}{3}r^{4}$, positive near $r = 0$ since $q > 0$; so $x$ is increasing for small $r > 0$. $N(0) = q > 0$, so $N^{-1/2}$ is smooth and positive near $r = 0$, on both sides. By clause (i), $G(r\\,dr, r\\,dr) = -r^{2}f = -N$, hence $G(r\\,dr/\\sqrt{N}, r\\,dr/\\sqrt{N}) = -1$; $G(\\dtS, \\dtS) = 1/f = x$; the angular entries are $-1$ and the frame is orthogonal. The Gram $\\operatorname{diag}(-1, x, -1, -1)$ is constant apart from the entry $x$, so it is smooth in $x$, it extends to $x < 0$ by the same formula, and its determinant $-x$ has a simple zero: by Theorem \\claimref{synthesis.tameness-splits-regularity-and-order}(1) the continuation is a tame corank-one degeneration, with radical the slot of $\\dtS$; the three surviving entries are negative, signature $(0,3)$, and the sides are $(1,3)$ for $x > 0$ and $(0,4)$ for $x < 0$. The function $y = r/\\sqrt{N}$ is smooth near $r = 0$ with $dy/dr = q^{-1/2} \\neq 0$ there, so it is a coordinate equivalent to $r$, and $x = y^{2}$. In clause (iv) the angular generators were $x^{c}d\\theta$; here $r\\,d\\theta = y\\sqrt{N}\\,d\\theta = x^{1/2}\\sqrt{N}\\,d\\theta$ and $\\sqrt{N}$, a smooth function of $r$ and so of $y = x^{1/2}$, is a function of $x$ only if $N$ is even in $y$, which by clause (iv) fails for $M \\neq 0$. The check \\texttt{check\\_counted\\_in\\_the\\_dying\\_entry\\_the\\_same\\_module\\_is\\_first\\_order} computes this Gram from the gauge field at points where $N$ is a rational square, the identity for $2N - rN'$ and the signatures.\n\n"
     "\\emph{Clause (v).}")
assert old in p; p=p.replace(old,new,1)
old="so (T1)-(T3) hold by Theorem \\claimref{synthesis.tameness-splits-regularity-and-order}(1); the radical"
assert old in p; p=p.replace(old,"so (T1)-(T3) hold for the rational continuation by Theorem \\claimref{synthesis.tameness-splits-regularity-and-order}(1), and the datum on $r \\geq 0$ is boundary-tame; the radical")
old="and (T3) fails; equivalently,"
assert old in p; p=p.replace(old,"and (T3) fails for the defining function $r$; equivalently,")
old="so the degeneration is tame by the same criterion;"
assert old in p; p=p.replace(old,"so the continuation is tame by the same criterion and the datum on $r \\geq 0$ is boundary-tame;")
open(d+'proof-main.tex','w').write(p)
# ---- check
c=open(d+'check.py').read()
c=c.replace('''(7) Q(dT)''','''(6') counted in x = r^2 / N, the Gram on (r dr / sqrt N, dt_S, mu) is diag(-1, x, -1, -1), det -x, with
     complement (0,3) and far side (0,4); x is increasing: 2N - r N' = 2 Q2 - 2 M r + (2 L / 3) r^4;
(7) Q(dT)''')
c+='''

def check_counted_in_the_dying_entry_the_same_module_is_first_order():
    premise(COMETRIC)
    premise(SPLIT)
    premise(INERTIA)
    ok = True
    # points where N is a rational square nn^2: choose r, M, L, nn and put Q2 = nn^2 + 2 M r - r^2 + (L/3) r^4
    for (M, L) in [(F(1), F(0)), (F(5, 4), F(3, 7)), (F(0), F(3)), (F(-2, 3), F(-1, 2))]:
        for s in [F(1, 5), F(1, 3), F(2, 3)]:
            for nn in [F(3, 2), F(2), F(7, 3)]:
                r = s * s
                Q2 = nn * nn + 2 * M * r - r * r + L * r ** 4 / 3
                if Q2 <= 0:
                    ok = False
                    continue
                N = Npol(M, Q2, L, r)
                ok = ok and N == nn * nn
                H = twoH(M, Q2, L, r) / 2
                unit_radial = GA.scal(r / nn, DR)                        # r dr / sqrt N
                Gx = gram(H, [unit_radial, dtS(M, Q2, L, r), MU1, MU2])
                x = r * r / N
                ok = ok and Gx == diag(-1, x, -1, -1) and det(Gx) == -x
                # x is increasing near the centre: N^2 dx/dr = r (2N - r N'), 2N - r N' = 2 Q2 - 2 M r + (2L/3) r^4
                Nprime = -2 * M + 2 * r - 4 * L * r ** 3 / 3
                ok = ok and 2 * N - r * Nprime == 2 * Q2 - 2 * M * r + 2 * L * r ** 4 / 3
    ok = ok and GA.congruence_signature(diag(-1, -1, -1))[:2] == (0, 3)
    for x in [F(1, 40), F(1, 9)]:
        ok = ok and GA.congruence_signature(diag(-1, x, -1, -1))[:2] == (1, 3)
        ok = ok and GA.congruence_signature(diag(-1, -x, -1, -1))[:2] == (0, 4)
    GA.check("counted in x = r^2 / N: Gram diag(-1, x, -1, -1) on the unweighted module, complement (0,3), far side (0,4)", ok)
    return ok
'''
open(d+'check.py','w').write(c)
