# fixes-DB (fix round, run 2026-12-03-r-theorem)

Entity: synthesis.no-exact-ladder-for-r-inside-the-continuum-mode-space (E2 in verify/RD.md).
check4: pending (orchestrator)

## For DA's E3

Text removed from E2 clause (v) for E3 clause (iv) ("What is and is not equivalent; proved"). Parts (a) and (b)
are the ones to take; (c) stays in E2. In E2 the unit is I_4 throughout this text. Premises it needs, at the
versions E2 pinned: synthesis.stationary-generator-states-and-the-edge-scaling@2 ((iii), the product
omega_1^x), synthesis.local-normality-at-the-edge-gives-the-null-ground-state@4 ((iv), (v)),
synthesis.null-vacuum-on-a-horizon-generator@1 ((iii), the Mellin symbol), hawking.i-state-continuum@5 (KMS
uniqueness; within quasi-free states its clause (3) suffices). Per the referee: call the equivalence on the
half "holding trivially, by uniqueness on both sides" (both sides single out one state within the class).

### Statement (as it stood in E2, clause (v))

\item[(v)] \emph{(The eternal hole: the edge condition against (R).)} On a generator of a horizon as in Theorem \claimref{synthesis.stationary-generator-states-and-the-edge-scaling}, with $K$ one-dimensional (or symbols acting as the identity on $K$), $\omega_{0}$ the null vacuum, and stationary meaning invariant under the boost, consider for a stationary gauge-invariant quasi-free state: (E), on the whole generator, the local Hilbert-Schmidt condition on an interval containing the edge (Theorem \claimref{synthesis.local-normality-at-the-edge-gives-the-null-ground-state}); (E$_{+}$), on the half-generator algebra $\CAR(L^{2}(\R_{+}, du))$, that $W_{\omega} - W_{0}$ be square integrable on $(0, \epsilon)^{2}$ for some $\epsilon > 0$; (R$_{c}$), on the half-generator algebra, that the state be KMS for the future-directed boost at rapidity period $2\pi$. Then: (a) on the half-generator algebra, (E$_{+}$), (R$_{c}$), "the state is the restriction of $\omega_{0}$" and "the state is the restriction of a state on the whole generator satisfying (E)" are equivalent; (b) on the whole generator (E) implies (R$_{c}$) on both halves and the converse fails, the product $\omega_{1}^{\times}$ of the two half I-states at $2\pi$ satisfying (R$_{c}$) on both halves and not (E); (c) (R$_{c}$) does not give the ladder wording at the mean frequency on any packet of positive frequencies, for which $n_{f} > m_{\beta}(\bar\varpi_{f})$ strictly ($m_{\beta}$ is strictly convex there), and the ladder wording on a packet does not give (R$_{c}$), by (iv).

### Proof of (a) and (b) (as it stood in E2)

\emph{(v).} \emph{(a).} The Mellin transform $(Mf)(w) = (2\pi)^{-1/2}\int_{0}^{\infty}u^{-1/2 - I_{4}w}f(u)\,du$ is unitary from $L^{2}(\R_{+}, du)$ to $L^{2}(\R, dw)$ and carries the boost's one-particle unitaries to multiplication by phases $e^{\mp I_{4}\kappa tw}$ (Theorem \claimref{synthesis.null-vacuum-on-a-horizon-generator}(iii)). Multiplication by $w$ has simple spectrum, so a bounded operator commuting with these phases is multiplication by a bounded Borel function: the symbol of a stationary gauge-invariant quasi-free state on the half-generator is $s(w)$, $0 \le s \le 1$. Its kernel on $u, v > 0$ is $(uv)^{-1/2}k_{s}(\ln u - \ln v)$ with $k_{s}$ the Fourier transform of $s$ (a tempered distribution), homogeneous of degree $-1$: $W_{s}(\lambda u, \lambda v) = \lambda^{-1}W_{s}(u, v)$. The restriction of $W_{0}$ is the case $s = m_{1}$, $m_{1}(w) = (1 + e^{-2\pi w})^{-1}$ (the same theorem). So $D = W_{s} - W_{0}$ is homogeneous of degree $-1$ on the quadrant. Suppose $D$ is square integrable on $(0, \epsilon)^{2}$. The shells $S_{j} = (0, 2^{-j}\epsilon)^{2} \setminus (0, 2^{-j-1}\epsilon)^{2}$, $j \ge 0$, are disjoint with union $(0, \epsilon)^{2}$, and $S_{j} = 2^{-j}S_{0}$; by homogeneity $\int_{S_{j}}|D|^{2} = \int_{S_{0}}|D|^{2}$ (the integrand scales by $2^{2j}$ and the area by $2^{-2j}$). The sum is finite, so each term vanishes, $D = 0$ on $(0, \epsilon)^{2}$ and, by homogeneity, on the quadrant; then $k_{s} = k_{m_{1}}$ and $s = m_{1}$ almost everywhere: $(\mathrm{E}_{+}) \Rightarrow \omega_{+} = \omega_{0}|_{+}$. That state is the continuum I-state at rapidity period $2\pi$ (the same theorem), which is (R$_{c}$); and (R$_{c}$) gives $\omega_{+} = \omega_{0}|_{+}$ by the uniqueness of the KMS state (Theorem \claimref{hawking.i-state-continuum}), for which $D = 0$. If $\omega_{+}$ is the restriction of a stationary gauge-invariant quasi-free state on the whole generator satisfying (E), that state is $\omega_{0}$ (Theorem \claimref{synthesis.local-normality-at-the-edge-gives-the-null-ground-state}(iv)); and $\omega_{0}$ is such an extension of $\omega_{0}|_{+}$. \emph{(b).} (E) gives $\omega = \omega_{0}$ and so (R$_{c}$) on both halves. The product $\omega_{1}^{\times}$ of the two half I-states at $2\pi$ is stationary, gauge-invariant and quasi-free, satisfies (R$_{c}$) on both halves and differs from $\omega_{0}$ in the cross-edge block (Theorem \claimref{synthesis.stationary-generator-states-and-the-edge-scaling}(iii)); it fails (E) (the cited theorem on local normality, (v)).

### Check function (as it stood in E2; uses `from fractions import Fraction as F`, `import GA`, `premise`;
EDGE, VAC, LOCNORM are the three synthesis ids above)

```python
def check_homogeneous_kernels_on_a_quadrant_have_equal_dyadic_shells():
    premise(EDGE)
    premise(VAC)
    premise(LOCNORM)
    # for D homogeneous of degree -1 the integral of D^2 over the shell (0, 2s)^2 minus (0, s)^2 does not
    # depend on s; exact form: midpoint sums on scaled grids agree, since the summand scales by lambda^-2
    # and the cell area by lambda^2
    def shell_sum(s, n, kern):
        h = F(s, n)
        tot = F(0)
        for a in range(0, 2 * n):
            for b in range(0, 2 * n):
                if a < n and b < n:
                    continue
                u, v = (a + F(1, 2)) * h, (b + F(1, 2)) * h
                tot += kern(u, v) ** 2 * h * h
        return tot

    def raw_sum(s, n, kern):
        h = F(s, n)
        return shell_sum(s, n, kern) / (h * h)

    k1 = lambda u, v: 1 / (u + v)
    k2 = lambda u, v: (u - 2 * v) / (u * u + v * v)
    c1 = F(43639201, 64033200)
    c2 = shell_sum(F(1), 3, k2)
    GA.check("pinned shell sum for 1/(u+v), three cells a side", shell_sum(F(1), 3, k1) == c1)
    GA.check("second kernel has a positive shell sum, other than the first", c2 > 0 and c2 != c1)
    # the sums of squares without the cell area scale as s^-2: 9 c / s^2 with three cells a side
    scales = {F(1): 9, F(1, 2): 36, F(1, 8): 576, F(3): 1}
    for s, factor in scales.items():
        GA.check("raw sums scale as s^-2 (first kernel)", raw_sum(s, 3, k1) == factor * c1)
        GA.check("raw sums scale as s^-2 (second kernel)", raw_sum(s, 3, k2) == factor * c2)
        GA.check("shell sums equal at every scale",
                 shell_sum(s, 3, k1) == c1 and shell_sum(s, 3, k2) == c2)
    # a kernel of degree -2 does not have the property: its shell sums scale as s^-2
    k3 = lambda u, v: 1 / (u + v) ** 2
    GA.check("degree -2 fails: the shell sum at half the scale is four times larger",
             shell_sum(F(1, 2), 3, k3) == 4 * shell_sum(F(1), 3, k3) and shell_sum(F(1), 3, k3) > 0)
    return True
```

## Fixes applied to E2 (verify/RD.md "E2" fixes 1-9 and the (iv) restatement)

runcheck.py under /tmp/gate-1.lock: 6 check functions, 77 PASS lines, no FAIL. check4: pending (orchestrator).
No rebuttal: every referee point was accepted.

1. Title: now "No exact ladder for (R) on a mode space of absolutely continuous spectrum". The formal statement
   says the stored Definition admits point spectrum, where ladders exist. The entity id (folder name) is
   unchanged, because the results filed alongside refer to it; listed as a maintainer decision.
2. Clause (iv), OVERSTATED: restated at every level. Now under (A') (Lebesgue spectrum on the whole line, the
   half-generator) for the full statement, and under (A'') (half line, the s-wave sector) the true weaker
   statement: for mean frequency w > 0 the occupations in the I-state at beta' fill exactly
   (m_beta'(w), 1/2), so the periods met are exactly 0 < p < beta'; no negative mean; ground state gives 0.
   (A) no longer names the s-wave sector for clause (iv). New check
   check_half_line_packets_are_never_colder_than_their_state pins this (19/68 against 1/5; the 0, 1, 3
   system for the hotter state has weights -12/5, 23/5, -6/5, not a measure). Technical, lay and one-liner
   follow.
3. Units: the ladder wording is written with the unit U of the algebra carrying the ladder, J on the radial
   atom and I_4 on continuum ladders; the two are said not to be identified. The GA check with J is said to
   be the radial atom's ladder.
4. Extraction: the twist-integral result (i) and positive-null-energy (iv) are named as holding the
   one-particle half of clause (i); the entity says that what is new is the statement for every element of
   the algebra. Both also cited in the Reading (as mentions, not used).
5. Lay: "cannot hold on any subsystem of the continuous picture"; the approximate match is said to be at a
   frequency fixed in advance (the packet's average), and the exact match at the frequency read off from the
   occupation is named as the same fact with the other choice of weight. Reading: other identifications
   (the window reading of the atom's ladders) are not excluded.
6. Clause (v)(a), (b) removed (text above, for E3); the pins on
   synthesis.stationary-generator-states-and-the-edge-scaling@2 and
   synthesis.local-normality-at-the-edge-gives-the-null-ground-state@4 and the shell check went with them.
   E2 keeps (v) as "against the continuum statement" and its Reading cites clause (iv) of the eternal-hole
   result in words. One-liner shortened to the three results that remain. The kill condition D3 is no
   longer recorded in E2's note (its home is E3 and the open-problem record).
7. Pins: hawking.imported-quasi-free-states-car-algebra@2 added and called in the checks; the note and the
   proof say that of hawking.i-state-continuum@5 only the identification of the state is used (uniqueness
   was needed only by the moved (v)(a)), and of synthesis.null-vacuum-on-a-horizon-generator@1 only (iii).
   The proof also says once that the pinned theorem's beta = 2 pi/kappa is any beta > 0.
8. (v), second half: no longer proved here; cites clause (iv)(a) of the window-mode result (with its
   (v)(a) for strictness) in words. One exact instance (2/9 against 1/5) stays in the check.
9. Clause (i): "the centre of the CAR algebra is the scalars" is named as imported (simplicity; Bratteli and
   Robinson vol. 2, Thm 5.2.5, from memory, not stored), the clause is headed "proved, given" it, and a
   finite exact instance of the odd-element step was added
   (check_odd_element_twisting_every_generator_is_zero, Cl(2,2)).

## Decisions arising (for the maintainer / Leon)
- Import the simplicity of the CAR algebra as a Fact and pin it in E2, or leave it named as imported.
- Rename E2's id to follow the new title, or keep it.
- Pinned links from E2 to E1 ((iv)(a), (v)(a)) and to E3 ((iv)), now cited in words only.
- My findings file attack-DB.md still describes clause (v)(a),(b) and D3 as in E2; the record of D3 belongs
  in E3 and the open-problem text (fired on the exterior half, trivially by uniqueness on both sides; not on
  the whole generator).

## Second pass (verify/R2.md, E2): one fix, applied
One-liner: the end, from "and single packets", replaced by the referee's wording verbatim (whole line: other
periods and the ground state; half line: only states at longer periods). Optional lay insertion also made
("on the horizon's light rays, where frequencies of both signs occur"). Text edit only; runcheck.py under
/tmp/gate-1.lock, once: no FAIL. check4: pending (orchestrator).
