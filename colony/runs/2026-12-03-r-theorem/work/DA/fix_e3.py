import re
def rep(t,old,new):
    pat=r'\s+'.join(re.escape(w) for w in old.split())
    ms=list(re.finditer(pat,t))
    assert len(ms)==1,(len(ms),old[:70])
    m=ms[0]
    return t[:m.start()]+new+t[m.end():]
t=open('entity.md').read()
title="Continuum form of (R) on the eternal hole from boost stationarity and an edge condition"
assert len(title)<=90
t=rep(t,"title: '(R) on the eternal hole from boost stationarity and a local condition at the edge'","title: '"+title+"'")
t=rep(t,"Past cone: no postulate; neither (R) nor (N+) is in it; both are named in lineage only, and",
"Past cone: no thermal postulate; neither (R) nor (N+) is in it; forms (E2a) to (E2c) have no postulate\n    in their cone; form (E2d) inherits the four foundational premises and the imported Facts of Theorem\n    (HS), among them the imported Kay-Wald Fact, which no step of the proof cites. (R) and (N+) are named\n    in lineage only, and")
t=rep(t,"(the identification of the Killing flow with the boost of the carrier, which those results compute, is therefore placed in hypothesis (E1) and discussed in the Reading as argued).",
"(the identification of the Killing flow with the boost of the carrier, which those results compute, is\n    therefore the named hypothesis (E0) of the statement).")
t=rep(t,"(D3, registered by the run) within stationary gauge-invariant quasi-free states the premise is equivalent to (R): did not fire on the algebra of the whole generators (clause (iv), the stored product state at c = 1), and holds trivially on the algebra of one half, where (R) on the continuum is already the whole state.",
"(D3) within stationary gauge-invariant quasi-free states the premise is\n    equivalent to (R): did not fire on the algebra of the whole generators (clause (iv)(b), the stored\n    product state at c = 1); fired on the exterior half, where the equivalence holds trivially, each side\n    singling out one state of the class (clause (iv)(a)). This entry is the home of that analysis; the\n    one-sided condition and its dyadic-shell proof were written for the result on ladders filed alongside\n    and moved here.")
t=rep(t,"(3) whether (E2d) is to be restated once a gravitational field covering the bifurcation surface (a Kruskal gauge) is stored: at present the chart containing the edge is taken from the literature;",
"(3) form (E2d) is worded locally: it needs a gravitational field on a neighbourhood of an edge\n    point only, and no such field is stored; whether one field covers the whole bifurcation surface (a\n    Kruskal gauge) in Gauge Theory Gravity is in doubt (Lasenby, Doran and Gull 1998 argue, from memory and\n    not read, that the full Kruskal extension is not a global solution there), so only the local wording is\n    used and the question is flagged; (5) whether the clause of\n    synthesis.positive-null-energy-gives-r-premises that computes (E0) is to be split out premise-free so\n    that (E0) can be pinned;")
t=rep(t,"are to be repinned on this theorem, with (E1), (E2) and the window reading as their named hypotheses,",
"are to be repinned on this theorem, with (E0), (E1), (E2) and the window reading of the atom's ladders\n    as their named hypotheses,")
t=rep(t,"the edge is the bifurcation surface, $\\beta_{t}$ is the action of the Killing flow with $t$ the Killing time, and $\\kappa = 1/(4M)$.","the edge is the bifurcation surface and $\\kappa = 1/(4M)$.")
t=rep(t,"\\begin{itemize}\n\\item[(E1)]","\\begin{itemize}\n\\item[(E0)] \\emph{(the Killing flow is the carrier's boost; a hypothesis, argued and not proved here)} the Killing flow of the eternal hole, $t$ the Killing time, acts on the generator field as $\\beta_{t}$, mapping each generator to itself and acting trivially on $K$ (computed in Theorem \\claimref{synthesis.positive-null-energy-gives-r-premises}(iii)(a), a clause that does not use that theorem's premise; not pinned here, because that theorem's past cone holds (N$_{+}$)). Clauses (i) to (iv) are statements about the carrier and $\\beta_{t}$ and do not use (E0); it is what makes them statements about the eternal hole;\n\\item[(E1)]")
t=rep(t,"on a gravitational field whose derived metric is smooth and globally hyperbolic on a region containing the edge points concerned, in the sense and scope of Theorem \\claimref{synthesis.hadamard-scaling-limit-premise}.",
"on a gravitational field, given on a neighbourhood of the edge points concerned, whose derived metric is smooth and globally hyperbolic there, in the sense and scope of Theorem \\claimref{synthesis.hadamard-scaling-limit-premise} (only a neighbourhood of an edge point is needed; no such field for the Schwarzschild solution is stored).")
t=rep(t,"(Theorem \\claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}(i) to (iii)).\n\\item[(iv)]",
"(Theorem \\claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}(i) to (iii)). The weights are the effective weights of that theorem, defined from the occupations, and the ladders are window ladders of the continuum, with unit $I_{4}$; they are not the ladders of the radial atom, with unit $J = e_{2}e_{3}$, on which Premise (R) is worded, and the identification of the two (the window reading of the atom's ladders) is not supplied by this result.\n\\item[(iv)]")
t=rep(t,"\\item[(ii)] \\emph{(The continuum statement of (R); proved.)}","\\item[(ii)] \\emph{(The continuum form of (R); proved.)}")
t=rep(t,"\\item[(iii)] \\emph{(The ladder wording of (R); proved.)}","\\item[(iii)] \\emph{(The window-ladder wording; proved.)}")
# clause (iv)
i=t.index("\\item[(iv)]"); j=t.index("\\end{enumerate}\n\\emph{Reading (argued).}")
new_iv=r"""\item[(iv)] \emph{(What is and is not equivalent; proved.)} Within stationary gauge-invariant quasi-free states, with $K$ one-dimensional or symbols acting as the identity on $K$, consider: (E), on the whole generator, the local Hilbert-Schmidt condition on an interval containing the edge (form (E2a)); (E$_{+}$), on the half-generator algebra $\CAR(L^{2}(\R_{+}, du))$, that $W_{\omega} - W_{0}$ be square integrable on $(0, \epsilon)^{2}$ for some $\epsilon > 0$; (R$_{c}$), on the half-generator algebra, that the state be KMS for the future-directed boost at rapidity period $2\pi$, the continuum form of (R). Then: (a) on the half-generator algebra, (E$_{+}$), (R$_{c}$), ``the state is the restriction of $\omega_{0}$'' and ``the state is the restriction of a state on the whole generator satisfying (E)'' are equivalent; the equivalence holds trivially, by uniqueness on both sides: each condition singles out one state within the class. (b) On the whole generator (E) implies (R$_{c}$) on both halves and the converse fails: the product $\omega_{1}^{\times}$ of the two half I-states at rapidity period $2\pi$ is stationary, gauge-invariant and quasi-free, satisfies (R$_{c}$) on both halves and not (E), its cross-edge block being zero where that of $\omega_{0}$ is $\tfrac{I_{4}}{2\pi}(u - v)^{-1}$; the half-thermal products at any other period satisfy (E1) and fail (E) and (R$_{c}$). In sum: on the whole generator (E1) with (E2) is strictly stronger than the thermal statement on the two halves (the excess is the cross-edge block, witness $\omega_{1}^{\times}$); on the exterior half its content, posed one-sidedly as (E$_{+}$), is equivalent to the continuum form of (R). The theorem is a uniqueness (characterisation) statement: the hypothesis names no period, and the $2\pi$ comes from the Mellin symbol of the null vacuum.
"""
t=t[:i]+new_iv+t[j:]
t=rep(t,"in that sense (R) is, for the eternal hole, a theorem given (E1) and (E2).","in that sense the continuum form of (R) is, for the eternal hole, a theorem given (E0), (E1) and (E2), and by (iv) it is a characterisation: seen from the exterior half the hypothesis is not weaker than the conclusion.")
t=rep(t,"the store has no gravitational field covering that surface, so (d) is stated in the scope of Theorem \\claimref{synthesis.hadamard-scaling-limit-premise} on a chart containing the edge points, whose existence (the Kruskal extension) is taken from the literature. That the Killing flow of the eternal hole acts on the generator field as $\\beta_{t}$, with the affine parameter $u = e^{\\kappa s}/\\kappa$ in Killing time $s$, is computed in Theorem \\claimref{synthesis.positive-null-energy-gives-r-premises}(iii)(a) (a clause that does not use that theorem's premise); here it is part of the setting, and (E1) is posed for $\\beta_{t}$.",
"the store has no gravitational field on a neighbourhood of that surface, so (d) is a conditional, stated locally in the scope of Theorem \\claimref{synthesis.hadamard-scaling-limit-premise}; that one field covers the whole bifurcation surface is not needed and not asserted. (E0), with the affine parameter $u = e^{\\kappa s}/\\kappa$ in Killing time $s$, is the stored computation named there; (E1) is posed for $\\beta_{t}$.")
t=rep(t,"its use is that, for the eternal hole, the results that rest on (R) can rest instead on (E1) and (E2), which carry no temperature.","its use is that, for the eternal hole, the results that rest on (R) can rest instead on (E0), (E1), (E2) and the window reading of the atom's ladders, none of which names a temperature. A second dictionary between ladders and the continuum is stored, the spectral fibres of Theorem \\claimref{synthesis.light-ray-continuum-is-the-twist-integral-of-arrays-and-window-values-are-twist-averages}(i), on which the Killing flow is a phase flow exactly and the weights are prescribed; it is not used here (its past cone holds (R)).")
t=rep(t,"are global and are not carried by a single gravitational field $(\\hb, \\Omega)$ on flat spacetime in the store;","are global and are not carried by a single gravitational field $(\\hb, \\Omega)$ on flat spacetime;")
t=rep(t,"and adds the mode-by-mode wording of (R) by the window theorem. It also records that the hypotheses are not the conclusion in disguise: the product of two independent thermal half-states at the Hawking temperature is stationary and thermal on each side, and fails the regularity condition at the bifurcation surface.",
"and adds the mode-by-mode wording on window ladders of the continuum, at effective weights, by the window theorem; the ladders of (R) itself belong to the radial atom, and reading them as window ladders is a separate step. It also records what is and is not equivalent. On the whole light rays the hypotheses are strictly stronger than the thermal statement on the two sides: the product of two independent thermal half-states at the Hawking temperature is stationary and thermal on each side, and fails the regularity condition at the bifurcation surface. On the outside half alone the hypothesis, posed one-sidedly, is equivalent to the thermal statement, trivially, because each singles out one state. So the theorem is a uniqueness (characterisation) statement: the hypothesis names no period, and the $2\\pi$ comes from the vacuum's own scaling behaviour.")
t=rep(t,"This is a known result of standard physics, assembled here from pieces the collection already had. It does not cover black holes formed by collapse.",
"Seen only from outside, though, the smoothness condition and the thermal statement pick out the same single state, so this characterises that state and does not derive it from something weaker. This is a known result of standard physics, assembled here from pieces the collection already had. It is stated for the continuum of modes along the horizon's light rays, not for the separate modes in which the series' assumption (R) is worded, and it does not cover black holes formed by collapse.")
i=t.index("## one-liner")
t=t[:i]+"## one-liner\nFor the eternal hole, a boost-stationary gauge-invariant quasi-free state of the generators' modes that is regular at the edge is the null vacuum (the Kay-Wald mechanism for the Dirac field on the generator algebra, assembled from stored results), so the continuum form of (R) holds at $2\\pi/\\kappa$ and its window-ladder wording at effective weights; on the exterior half the hypothesis is equivalent to the conclusion.\n"
t=t.replace("- kind: check\n  ref: check.py::check_exterior_half_carries_the_ladder_wording_at_rapidity_period_two_pi","- kind: check\n  ref: check.py::check_exterior_half_carries_the_ladder_wording_at_rapidity_period_two_pi\n- kind: check\n  ref: check.py::check_homogeneous_kernels_on_a_quadrant_have_equal_dyadic_shells")
open('entity.md','w').write(t)

p=open('proof-main.tex').read()
i=p.index("\\emph{(iv)}"); j=p.index("\\emph{Checks.}")
new=r"""\emph{(iv)} \emph{(a).} The Mellin transform $(Mf)(w) = (2\pi)^{-1/2}\int_{0}^{\infty}u^{-1/2 - I_{4}w}f(u)\,du$ is unitary from $L^{2}(\R_{+}, du)$ to $L^{2}(\R, dw)$ and carries the boost's one-particle unitaries to multiplication by phases $e^{\mp I_{4}\kappa tw}$ (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(iii)). Multiplication by $w$ has simple spectrum, so a bounded operator commuting with these phases is multiplication by a bounded Borel function: the symbol of a stationary gauge-invariant quasi-free state on the half-generator is $s(w)$, $0 \le s \le 1$. Its kernel on $u, v > 0$ is $(uv)^{-1/2}k_{s}(\ln u - \ln v)$ with $k_{s}$ the Fourier transform of $s$ (a tempered distribution), homogeneous of degree $-1$: $W_{s}(\lambda u, \lambda v) = \lambda^{-1}W_{s}(u, v)$. The restriction of $W_{0}$ is the case $s = m_{1}$, $m_{1}(w) = (1 + e^{-2\pi w})^{-1}$ (the same theorem). So $D = W_{s} - W_{0}$ is homogeneous of degree $-1$ on the quadrant. Suppose $D$ is square integrable on $(0, \epsilon)^{2}$. The shells $S_{j} = (0, 2^{-j}\epsilon)^{2} \setminus (0, 2^{-j-1}\epsilon)^{2}$, $j \ge 0$, are disjoint with union $(0, \epsilon)^{2}$, and $S_{j} = 2^{-j}S_{0}$; by homogeneity $\int_{S_{j}}|D|^{2} = \int_{S_{0}}|D|^{2}$ (the integrand scales by $2^{2j}$ and the area by $2^{-2j}$). The sum is finite, so each term vanishes, $D = 0$ on $(0, \epsilon)^{2}$ and, by homogeneity, on the quadrant; then $k_{s} = k_{m_{1}}$ and $s = m_{1}$ almost everywhere: (E$_{+}$) gives that the state is the restriction of $\omega_{0}$. (This is the argument of Theorem \claimref{synthesis.local-normality-at-the-edge-gives-the-null-ground-state}(v) read on a quadrant.) That state is the continuum I-state at rapidity period $2\pi$ (the same theorem on the null vacuum), which is (R$_{c}$); and (R$_{c}$) gives the restriction of $\omega_{0}$ by the uniqueness of the KMS state stated there, for which $D = 0$. If the state is the restriction of a stationary gauge-invariant quasi-free state on the whole generator satisfying (E), that state is $\omega_{0}$ (clause (i), form (E2a)); and $\omega_{0}$ is such an extension of its own restriction. Each of the four conditions thus singles out the one state $\omega_{0}$ restricted to the half, which is why the equivalence is trivial. \emph{(b).} (E) gives $\omega = \omega_{0}$ and so (R$_{c}$) on both halves. Stored: Theorem \claimref{synthesis.stationary-generator-states-and-the-edge-scaling}(iii) for the family $\omega_{c}^{\times}$ (each stationary, even, gauge-invariant quasi-free; on each half the I-state at rapidity period $2\pi c$; half difference $\tfrac{I_{4}}{2\pi}(uv)^{-1/2}g_{c}(y)$ with $g_{c}(y) = -\tfrac{1}{24}(c^{-2} - 1)y + O(y^{3})$; cross-edge block zero against $\tfrac{I_{4}}{2\pi}(u - v)^{-1}$ for $\omega_{0}$), and Theorem \claimref{synthesis.local-normality-at-the-edge-gives-the-null-ground-state}(v) for their failure of the local Hilbert-Schmidt condition on every interval containing the edge. At $c = 1$ the state $\omega_{1}^{\times}$ satisfies (R$_{c}$) on both halves and is not $\omega_{0}$, so it fails (E). For $c \neq 1$, by clause (vi) of Theorem \claimref{synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state}, the restriction of $\omega_{c}^{\times}$ to the future half, which is invariant, gauge-invariant and quasi-free and is not the I-state at $2\pi/\kappa$, fails the ladder wording at that period with confined weights on some window mode.

"""
p=p[:i]+new+p[j:]
p=rep(p,"while in the half-thermal product at $c = 3$ the same mode needs a weight outside the window.","while in the half-thermal product at $c = 3$ the same mode needs a weight outside the window; and for (iv)(a), that midpoint sums of the squares of two kernels homogeneous of degree $-1$ over the shell $(0, 2s)^{2} \\setminus (0, s)^{2}$ are the same at $s = 1, \\tfrac12, \\tfrac18, 3$, while a kernel of degree $-2$ gives four times as much at half the scale.")
open('proof-main.tex','w').write(p)

c=open('check.py').read()
c=c.replace("""      window theorem), against the half-thermal product at three times the period.
""","""      window theorem), against the half-thermal product at three times the period;
(iv)' the dyadic shells of clause (iv)(a): for a kernel homogeneous of degree -1 on a quadrant the
      integral of its square over the shell (0, 2s)^2 minus (0, s)^2 does not depend on s.
""")
c+='''

def check_homogeneous_kernels_on_a_quadrant_have_equal_dyadic_shells():
    premise(EDGE_ID)
    premise(VAC_ID)
    premise(LOCAL_ID)
    # for D homogeneous of degree -1 the integral of D^2 over the shell (0, 2s)^2 minus (0, s)^2 does not
    # depend on s; exact form: midpoint sums on scaled grids agree, since the summand scales by lambda^-2
    # and the cell area by lambda^2
    def shell_sum(s, n, kern):
        h = F(s) / n
        tot = F(0)
        for a in range(0, 2 * n):
            for b in range(0, 2 * n):
                if a < n and b < n:
                    continue
                u, v = (a + F(1, 2)) * h, (b + F(1, 2)) * h
                tot += kern(u, v) ** 2 * h * h
        return tot

    def raw_sum(s, n, kern):
        h = F(s) / n
        return shell_sum(s, n, kern) / (h * h)

    k1 = lambda u, v: 1 / (u + v)
    k2 = lambda u, v: (u - 2 * v) / (u * u + v * v)
    c1 = F(43639201, 64033200)
    c2 = shell_sum(F(1), 3, k2)
    ok = shell_sum(F(1), 3, k1) == c1
    ok = ok and c2 > 0 and c2 != c1
    # the sums of squares without the cell area scale as s^-2: 9 c / s^2 with three cells a side
    scales = {F(1): 9, F(1, 2): 36, F(1, 8): 576, F(3): 1}
    for s, factor in scales.items():
        ok = ok and raw_sum(s, 3, k1) == factor * c1 and raw_sum(s, 3, k2) == factor * c2
        ok = ok and shell_sum(s, 3, k1) == c1 and shell_sum(s, 3, k2) == c2
    # a kernel of degree -2 does not have the property: its shell sum at half the scale is four times larger
    k3 = lambda u, v: 1 / (u + v) ** 2
    ok = ok and shell_sum(F(1, 2), 3, k3) == 4 * shell_sum(F(1), 3, k3) and shell_sum(F(1), 3, k3) > 0
    return GA.check("quadrant: degree -1 kernels have equal dyadic shell sums (43639201/64033200 for 1/(u+v)); degree -2 does not", ok)
'''
open('check.py','w').write(c)
