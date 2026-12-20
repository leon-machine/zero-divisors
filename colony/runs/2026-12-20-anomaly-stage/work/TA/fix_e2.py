d='store/claims/synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r/'
t=open(d+'entity.md').read()
def rep(a,b):
    global t
    assert t.count(a)==1, (t.count(a), a[:90])
    t=t.replace(a,b)
rep("status: proved\n","status: conjectured\n")
rep("The mean density $\\rho_{o}$ of the oscillating phase (the mean of $3\\bar{M}_{P}^{2}H^{2}$ when it is alone) is transferred",
    "The density $\\rho_{o} = 3\\bar{M}_{P}^{2}\\bar H^{2}$ of the oscillating phase, $\\bar H$ its mean Hubble rate ($\\rho_{o} = \\tfrac43\\bar{M}_{P}^{2}/t^{2}$ when it is alone: the dust density of the mean law $a \\propto t^{2/3}$, not the mean of $3\\bar{M}_{P}^{2}H^{2}$, which is $2\\bar{M}_{P}^{2}/t^{2}$), is transferred")
rep("taken in the bracket $0.0070 \\le s \\le 0.029$ (the second source, Eq. (8));",
    "taken in the bracket $0.0070 \\le s \\le 0.029$ (the second source, Eq. (8)); the bracket is not derived: it spans two mutually inconsistent statements of that one source as read (its interval $|\\xi - \\tfrac16| < 0.007$ and its two temperatures give $0.0071$ and $0.0082$, its sentence that the width is about $140$ times lower gives $0.029$) and an estimate from memory, $0.008$;")
rep("Each channel lies outside (A): (DR1) needs a field that is not conformally covariant, (DR2) interactions, (DR3) a mass.\n\\end{itemize}",
    "Each channel lies outside (A): (DR1) at $\\xi \\ne \\tfrac16$ needs a field that is not conformally covariant, (DR2) interactions, (DR3) a mass.\n\\end{itemize}\n\\emph{How the hypotheses are split.} (A) and (DR) cannot hold of the same content at the same time, so each clause says which it uses. \\emph{During the stage} the equation $(\\star)$ and its hypotheses (A), (E) are used, with the departures of (DR) neglected there; this is argued, not proved: the rates of (DR) are below $10^{-12}$ of the Hubble rate of the stage ($\\Gamma/H_{k} = 5 \\times 10^{-13}$ in (i)), and the term in $\\alpha$ is of relative size $10^{-10}$ whichever content it counts. \\emph{After the stage} (DR) is used. In clauses (i) to (v) the doublets are at the stored tree-level coupling $\\xi = 0$ (\\claimref{synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt}: the store records $\\xi_{R} = 0$ at tree level for the rung field's doublets), so (A) is meant for the forty-eight Weyl fields and the twelve vectors only ($\\alpha = 7/(40\\pi^{2})$, clause (ii) of the trace-anomaly theorem) and the doublets enter only through (DR1) and through $g$. In clause (vi) the doublets are conformally coupled, (A) is meant for the free content ($\\alpha = 127/(720\\pi^{2})$), and the departure is the interaction of (DR2).\n\n\\emph{Status of the clauses.} The result is conjectured as a whole. Computed in exact arithmetic given the hypotheses, with $N_{0}$ as a parameter: (i), the formula of (ii), and the comparison of (v) with the cap for every $N_{0}$ from $50$ to $60$. Resting in addition on two constants from floating-point integration, entered as brackets: (iii), and through it the brackets of $N_{0}$ used in (ii), (iv) and (v). Resting on the bracket of (DR2): (vi). The Reading is argued.")
rep("at the stored tree-level curvature coupling $\\xi = 0$ (clause (ii) of the trace-anomaly theorem, which notes that they then fall outside (A)).",
    "at the stored tree-level curvature coupling $\\xi = 0$ (the result cited above; clause (ii) of the trace-anomaly theorem notes that they then fall outside (A)).")
rep("\\item[(ii)] \\emph{(The temperature; computed given (A), (E), (SR), (DR).)}",
    "\\item[(ii)] \\emph{(The temperature; computed given (E), (SR), (DR1) and (A) as split above.)}")
rep("So $N_{0}$ is fixed by the content and its couplings with no further choice.",
    "So $N_{0}$ is fixed by the content and its couplings with no further choice. Two assumptions are built into the equation: no entropy is released between $T_{r}$ and today, so that $g_{s}a^{3}T^{3}$ is conserved from $g_{s} = 116$ to $\\tfrac{43}{11}$; and $g = 116$ and $\\Gamma$ are those of one tower, so that with an equal share going to a mirror copy $g$, $\\Gamma$ and $N_{0}$ change.")
rep("As an exposure outside the store: the index is $3.2$ to $3.5$ of its standard deviations below the value $0.9743 \\pm 0.0034$ reported for the ACT DR6 combination, taken at face value as a single number.",
    "As an exposure outside the store (not stored; nothing here is imported): at face value, as a single number, the index is $3.2$ to $3.5$ standard deviations below $0.9743 \\pm 0.0034$, the value for the combination of Planck, ACT DR6 and DESI data as read on the HTML page of arXiv:2511.06640v2; that source itself reports a tension of about two standard deviations when the model is fitted to the data directly. Both figures belong together.")
rep("The stored cap on the lower heavy neutrino scale is $7.3 \\times 10^{8}$ GeV (\\claimref{synthesis.untuned-fit-caps-lightest-heavy-neutrino}, on its untuned fit), and Premise \\claimref{neutrino.r-descent-reheats-below-lower-heavy} asks that the temperature at which the radiation field begins be below that scale.",
    "The stored cap on the lower heavy neutrino scale is $7.3 \\times 10^{8}$ GeV (\\claimref{synthesis.untuned-fit-caps-lightest-heavy-neutrino}: on a representative untuned fit, which rests on Premise (EW), \\claimref{standard-model.premise-ew-equal-weight}, and with the lower heavy scale read as that fit's lightest heavy mass). Premise \\claimref{neutrino.r-descent-reheats-below-lower-heavy} bounds $T_{\\mathrm{desc}}$ by that scale; here $T_{\\mathrm{desc}}$ is read as the temperature at which the radiation field begins, $T_{r}$.")
rep("\\item[(v)] \\emph{(Against Premise (R); computed.)}", "\\item[(v)] \\emph{(Against Premise (R); computed, in exact arithmetic for every $N_{0}$ from $50$ to $60$.)}")
rep("\\item[(vi)] \\emph{(The reading with conformally coupled doublets; computed given (DR2).)}", "\\item[(vi)] \\emph{(The reading with conformally coupled doublets; computed given (DR2) and its bracket, which is not derived.)}")
rep("\\item[(iv)] \\emph{(The numbers against the stored record; computed.)}", "\\item[(iv)] \\emph{(The numbers against the stored record; computed on the bracket of (iii).)}")
rep("\\item[(iii)] \\emph{(The exit of the pivot; computed, with two numerical constants.)}", "\\item[(iii)] \\emph{(The exit of the pivot; computed with two constants from floating-point integration, not proved.)}")
rep("Premise (R) in the form $T_{r} \\le$ the lower heavy scale; the stored cap, that is the untuned fit or the identification of the two papers' scales that the cap rests on;",
    "Premise (R) with $T_{\\mathrm{desc}}$ read as $T_{r}$; the stored cap, that is the representative untuned fit under Premise (EW) or the identification of the two papers' scales that the cap rests on;")
rep("Before $H = \\Gamma$ the radiation already produced has, if it thermalises at once,", "Before $H = \\Gamma$ the radiation already produced has, if it thermalises at once (argued; thermalisation is not examined),")
rep("Premise (R) has twelve stored results in its future cone;", "Premise (R) had twelve stored results in its future cone before this result and the one on a decay through the shared metric were filed;")
rep("but the plasma is hotter before the radiation field begins, so the premise's purpose is still exposed.",
    "but the plasma is hotter before the radiation field begins if it thermalises at once (argued), so the premise's purpose is still exposed. The result is conjectured as a whole: the comparison with the cap at the stored coupling is exact arithmetic given the hypotheses, while the value of $N_{0}$ rests on two constants from floating-point integration and the conformal reading on a bracket that is not derived; the temperatures and the count $g = 116$ are for one tower, with no entropy released after the radiation field begins.")
rep("and even then the first heat produced is much hotter than the limit for a while.",
    "and even then the first heat produced is much hotter than the limit for a while, if it settles into a common temperature at once, which is argued and not shown.")
rep("Matching the expansion from the exit of the pivot scale through the stage, the oscillating phase and the radiation field to the present fixes the one remaining quantity, $N_{0} = 53.9$, with no choice left, and so the predictions: $n_{s} = 0.963$, tensor ratio $0.0041$, running $-0.0007$, half a standard deviation from the stored index.",
    "Matching the expansion from the exit of the pivot scale through the stage, the oscillating phase and the radiation field to the present fixes the one remaining quantity, $N_{0} = 53.9$, with no choice left, and so the predictions: $n_{s} = 0.963$, tensor ratio $0.0041$, running $-0.0007$, half a standard deviation from the stored index. Against the newer combination of Planck, ACT and DESI data, which the store has not imported, the index is about $3.3$ standard deviations low at face value, and about two when the model is fitted directly, by the one source read.")
rep("the mechanism contradicts Premise (R) taken with the untuned fit.", "the mechanism contradicts Premise (R), read as a bound on that temperature and taken with the representative untuned fit under Premise (EW).")
rep("Given (A), (E), (SR) and the literature's decay rates (DR), the oscillation that ends the curvature-squared stage heats",
    "Conjectured as a whole (the comparison with the cap is exact given the hypotheses; $N_{0}$ rests on two floating-point constants): given (E), (SR), (A) during the stage and the literature's decay rates (DR) after it, the oscillation that ends the curvature-squared stage heats")
rep("times the stored cap $7.3 \\times 10^{8}$ GeV of Premise (R); with conformally coupled doublets",
    "times the stored cap $7.3 \\times 10^{8}$ GeV (untuned fit under (EW)) on the $T_{\\mathrm{desc}}$ of Premise (R), read as $T_{r}$; with conformally coupled doublets")
rep("the cap 7.3e8 GeV and the premise are compared with,\n    cited by reference with no uses edge and no assumes edge, and the check holds the cap as a literal.",
    "the cap 7.3e8 GeV and the premise are compared with,\n    cited by reference with no uses edge and no assumes edge (the cap from\n    synthesis.untuned-fit-caps-lightest-heavy-neutrino at version 2, which rests on Premise (EW) and a\n    representative untuned fit and assumes Premise (R); the tree-level coupling xi = 0 from\n    synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt at version 1), and the\n    check holds the cap as a literal. Status conjectured: clause (iii) rests on two floating-point constants,\n    clause (vi) on a bracket that is not derived, and the stage result's account of what follows the stage is\n    argued. The postulates of the derived holds-given enter through whole-entity pins; of them this result uses\n    the stored content (eight scalar components, g = 116), which holds given the content postulates of that cone.")
open(d+'entity.md','w').write(t)

p=open(d+'proof-main.tex').read()
def repp(a,b):
    global p
    assert p.count(a)==1, (p.count(a), a[:90])
    p=p.replace(a,b)
repp("the oscillating phase of its clause (iv) with mean $H = 2/(3t)$ and the expansion", "the oscillating phase of its Reading (argued there) with mean $H = 2/(3t)$ and the expansion")
repp("the statement that under (A) the oscillating phase does not end,", "its clause (iv), that under (A) no term of the equation feeds the radiation term, with the argued consequence that the oscillating phase persists,")
repp("with the sentence there that at the stored tree-level coupling $\\xi = 0$ the doublets fall outside (A).",
     "with the sentence there that at the stored tree-level coupling $\\xi = 0$ the doublets fall outside (A); that coupling is the stored reading of \\claimref{synthesis.no-single-curvature-coupling-serves-the-sakharov-zero-and-the-kasner-tilt}, cited by reference. With $H_{k} = M\\sqrt{N_{0}/3}$ and the $\\Gamma$ below, $\\Gamma/H_{k} = \\sqrt{3/N_{0}}/(24\\pi|b|)$, about $5 \\times 10^{-13}$: this is the size of what is neglected when (A) is used during the stage.")
repp("\\emph{(iii).} By clause (iv) of the stage theorem, for $1/M \\ll t \\ll 1/\\Gamma$", "\\emph{(iii).} By the Reading of the stage theorem (argued, with the constant $c$ numerical), for $1/M \\ll t \\ll 1/\\Gamma$")
repp("On that law $\\rho_{o} = \\tfrac43\\bar{M}_{P}^{2}/t^{2}$,", "On that law $\\rho_{o} = 3\\bar{M}_{P}^{2}\\bar H^{2} = \\tfrac43\\bar{M}_{P}^{2}/t^{2}$ with $\\bar H = 2/(3t)$, the density of (DR),")
repp("After the decay the radiation's entropy is conserved,", "After the decay the radiation's entropy is taken to be conserved (an assumption: no entropy release between $T_{r}$ and today; the count $g = 116$ is one tower's),")
repp("The one source read on it (the HTML page of arXiv:2511.06640v2) states the tension of the model with that data, when the model is fitted directly, as about two standard deviations; the face-value figure here compares single numbers and ignores correlations.",
     "The value is the one given for the combination of Planck, ACT DR6 and DESI data on the HTML page of arXiv:2511.06640v2, the one source read on it; that source states the tension of the model with that data, when the model is fitted directly, as about two standard deviations. The face-value figure here compares single numbers and ignores correlations, and the two figures are to be quoted together.")
repp("\\emph{(v).} $T_{r}/(7.3 \\times 10^{8}\\ \\mathrm{GeV})$ lies", "\\emph{(v).} The cap is that of \\claimref{synthesis.untuned-fit-caps-lightest-heavy-neutrino} (cited by reference: a representative untuned fit under Premise (EW), the lower heavy scale read as the fit's lightest heavy mass), and Premise \\claimref{neutrino.r-descent-reheats-below-lower-heavy} is read with $T_{\\mathrm{desc}} = T_{r}$. $T_{r}/(7.3 \\times 10^{8}\\ \\mathrm{GeV})$ lies")
repp("if the radiation is thermal; at $Mt = 10$", "if the radiation is thermal at once (argued; not examined); at $Mt = 10$")
open(d+'proof-main.tex','w').write(p)

c=open(d+'check.py').read()
a="""    ok = ok and F(43, 10) * 10 ** 11 < N0_LO ** 2 / (PI_HI * AS) and N0_HI ** 2 / (PI_LO * AS) < F(45, 10) * 10 ** 11
"""
b=a+"""    # what is neglected during the stage: (Gamma/H_k)^2 = (3/N0) (pi A_s/N0^2)^2, Gamma/H_k about 5e-13
    r2_hi = (3 / N0_LO) * (PI_HI * AS / N0_LO ** 2) ** 2
    r2_lo = (3 / N0_HI) * (PI_LO * AS / N0_HI ** 2) ** 2
    ok = ok and (F(5, 10 ** 13)) ** 2 < r2_lo and r2_hi < (F(6, 10 ** 13)) ** 2
"""
assert a in c; c=c.replace(a,b)
a="""    # before H = Gamma: rho_o = (4/3) Mbar^2/t^2, a = K t^(2/3),"""
b="""    # the density of (DR): rho_o = 3 Mbar^2 Hbar^2 with Hbar = 2/(3t) is (4/3) Mbar^2/t^2, not the mean 2 Mbar^2/t^2
    ok = ok and 3 * F(2, 3) ** 2 == F(4, 3) and 3 * F(2, 3) != 3 * F(2, 3) ** 2
    # before H = Gamma: rho_o = (4/3) Mbar^2/t^2, a = K t^(2/3),"""
assert a in c; c=c.replace(a,b)
open(d+'check.py','w').write(c)
y=open(d+'coverage.yaml').read()
a="Gamma between 70 and 75 GeV and M/Gamma between 4.3e11 and 4.5e11 on the bracket of N0'"
b="Gamma between 70 and 75 GeV and M/Gamma between 4.3e11 and 4.5e11 on the bracket of N0; Gamma/H_k between 5e-13 and 6e-13'"
assert a in y; y=y.replace(a,b)
a="thermalisation of the radiation is part of (DR)'"
b="thermalisation of the radiation is part of (DR); that the departures of (DR) may be neglected during the stage is argued, the check gives only their size'"
assert a in y; y=y.replace(a,b)
a="g_s0 = 43/11 is the standard value, entered as such'"
b="g_s0 = 43/11 is the standard value, entered as such; no entropy release after T_r and the count g = 116 of one tower are assumptions of the matching'"
assert a in y; y=y.replace(a,b)
open(d+'coverage.yaml','w').write(y)
print("done")
