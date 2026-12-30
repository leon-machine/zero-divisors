---
id: synthesis.lightest-neutrino-mass-on-the-real-texture-with-no-120
kind: claim
version: 1
title: 'The lightest neutrino mass on the real texture with no 120'
status: proved
region: synthesis
subject: neutrinos
tags: [flavour-and-mixing, seesaw-and-majorana, confronted-with-data]
proposed_by:
  kind: ai
  session: 2026-12-30-decidable
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction (the question of whether Premise (H) is forced or chosen, the texture, the instruction to replace a local search by exact statements)
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-30-decidable
review: draft
derivations:
- name: main
  uses:
  - neutrino.breaking-relation@3
  - synthesis.theta23-at-s3-s2-direction@3
  - synthesis.solar-angle-light-plane-sum-rule@1
  - synthesis.no-120-excludes-hierarchical-second-stage@2
  - neutrino.rank-one-seesaw-ordering-sum-double@9
  - synthesis.imported-nufit-6-oscillation-parameter-ranges@1
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_determinant_of_the_texture_and_product_of_the_light_masses
- kind: check
  ref: check.py::check_zero_locus_and_the_massless_state
- kind: check
  ref: check.py::check_hierarchy_bound_for_positive_ratio
- kind: check
  ref: check.py::check_instances_with_lightest_mass_at_most_a_tenth_of_a_millielectronvolt
- kind: check
  ref: check.py::check_instances_without_the_hierarchy_and_on_the_stored_charged_branch
- kind: check
  ref: check.py::check_instances_at_most_a_tenth_of_a_millielectronvolt_beyond_norm_one
- kind: check
  ref: check.py::check_inverted_ordering_instance_and_the_stored_phase_ranges
lineage:
  motivated_by:
  - neutrino.h-second-stage-hierarchical
  - synthesis.no-120-excludes-hierarchical-second-stage
  - neutrino.double-prediction-sum-predicted-floor
extraction:
  open_problem: op.second-order-breaking
  note: >-
    Filed against the item "Premise (H) as a choice of point" of op.second-order-breaking (added 28 December
    2026), which asks for the real texture with no 120 to be diagonalised exactly in place of an unstored local
    search. What is proved here: the product of the three light masses in closed form, the exact locus of a
    massless lightest state, a bound on the hierarchy for positive M3/alpha, and twelve points with rational
    parameters whose observables are enclosed by exact rational arithmetic. These are existence statements
    at points; no region is searched with certification and no interval of masses is proved to be covered.
    Independence of Premise (H): the pin to neutrino.rank-one-seesaw-ordering-sum-double is used only for the two
    splitting windows it quotes from the data; none of its clauses, and not the premise stated inside it, is
    used, and (H) enters this entry only as the threshold 0.1 meV that is tested. The store lists the result
    as holding given the postulates of that pin's past cone; the argument uses none of them. Windows: a point
    counts as fitting an ordering only inside the windows of one single analysis of the imported global fit
    for that ordering, never their union (a point with sin^2 theta_23 = 0.5963, which only the union with the
    inverted-ordering windows admits, is not counted for normal ordering). What is NOT proved here and is not
    part of the statement: the boundary of the region in which the lightest mass is at most 0.1 meV. A
    global floating-point sampling (1.6 million neutrino points with both signs of M3/alpha,
    1 <= |M3/alpha| <= 10^6, operator norm of the neutrino breaking at most 1, matched against the three
    charged-lepton curves found with operator norm at most 1; 615 thousand solutions inside one of the two
    normal-ordering analyses; local refinement) gives these figures, each computed and none certified.
    Smallest |b0| with the lightest mass at most 0.1 meV: 0.057 for negative M3/alpha (at M3/alpha near -5.3,
    where the norm of B is 0.95) and 0.021 at -10^6; for positive M3/alpha 0.66 (norm 1.23) up to 10^3, 0.22
    up to 10^4, 0.022 up to 10^6. Smallest operator norm of B with the lightest mass at most 0.1 meV: 0.53
    (M3/alpha near -46), 0.40 (up to 10^4 in modulus on either sign), 0.041 (up to 10^6). With norm at most 1
    and positive M3/alpha the smallest lightest mass found is 0.16 meV up to 10^2, 0.15 meV up to 10^3, 0.015 meV
    up to 10^4 and falls as the inverse of M3/alpha beyond; no solution was found with positive M3/alpha
    below 12 or with negative M3/alpha above -4.6. On the stored charged-lepton branch (a0 near +0.286) no
    solution was found with positive M3/alpha and norm at most 1, and with negative M3/alpha the smallest
    lightest mass found is 0.66 meV (at norm 1). With b0 positive, a lightest mass at most 0.1 meV was found
    only for |M3/alpha| above 3 times 10^4. The largest lightest mass found at norm at most 1 is 47 meV (on the
    stored charged-lepton branch, M3/alpha near -14; not certified, the certified point at norm below 1 has
    25.9 meV). The unstored figures of 24 December 2026 (0.25 near -7; 1.03, 0.37 and 0.038 on the positive
    sign) are undercut by certified points of clause (iv) (|b0| = 0.07 at M3/alpha = -4.691; 0.72 at 10^3;
    0.25 at 10^4); they were recorded as upper bounds, so this corrects the reading drawn from them, not the
    figures. Decided on 30 December 2026 (Leon Butler): Premise (H) is restated as the choice of the region
    described here (neutrino.h-second-stage-hierarchical, version 2), its extent labelled computed; the
    measure of the breaking in that restatement is the operator norm, with |b0| quoted beside it. This entry
    still uses the premise nowhere: it supplies the certified points and the definition of fitting, and
    the sampled figures above remain computed and uncertified. Added in review on 30 December 2026, clause
    (vii): two certified points with lightest mass at most 0.1 meV at norm of B above one, one on the stored
    charged-lepton branch (a0 = 0.286568, M3/alpha = -3, norm 4.27) and one at M3/alpha = 66 (norm 1.32).
    They show that every sampled statement above about the stored branch, about positive M3/alpha and about
    the smallest |M3/alpha| holds only inside the sampled domain, norm at most 1, and is an effect of that
    cap: on the stored branch the least lightest mass found falls with the cap on the norm, 0.67 meV at 1,
    0.55 at 1.25, 0.45 at 1.5, 0.29 at 2, 0.18 at 2.5, 0.10 at 3 and 0.02 at 4 (floating point, computed in
    review, not certified). No point with a0 on the stored branch and M3/alpha = 66 together was found
    (floating point, few starts). Transport-absent: linear algebra of the
    stored textures against stored data windows.
---

## formal
\emph{Setting.} Family matrices are real $3 \times 3$ matrices in the textures' basis, with $u' = (1,1,1)^{\mathsf T}$, $\J = u'u'^{\mathsf T}$, $\Pi = 1 - \J/3$, $E = e_{3}e_{3}^{\mathsf T}$ (the $S_{3} \to S_{2}$ direction of Proposition \claimref{synthesis.theta23-at-s3-s2-direction}) and $P_{12}$ the exchange of the first two families. The real symmetric matrices odd under $P_{12}$ are spanned by $O_{1} = \mathrm{diag}(1,-1,0)$ and $O_{2} = e_{1}e_{3}^{\mathsf T} + e_{3}e_{1}^{\mathsf T} - e_{2}e_{3}^{\mathsf T} - e_{3}e_{2}^{\mathsf T}$. The \emph{real texture with no $120$} is
\[
M_{e} = c\,(\J + A),\quad A = a_{0}E + a_{1}O_{1} + a_{2}O_{2};\qquad \mD = d\,(\J + B),\quad B = b_{0}E + b_{1}O_{1} + b_{2}O_{2};\qquad M_{R} = \alpha\Pi + M_{3}\J/3 ,
\]
with $m_{\nu} = \mD M_{R}^{-1}\mD^{\mathsf T}$ and $\rho = M_{3}/\alpha \neq 0$ of either sign: the textures of Lemma \claimref{neutrino.breaking-relation} with the first stage along $E$ and the most general real second stage that the absence of a $120$ leaves, a symmetric one (clause (i) of \claimref{synthesis.no-120-excludes-hierarchical-second-stage}; $X_{s}$ of Proposition \claimref{synthesis.solar-angle-light-plane-sum-rule} is $(b_{1}O_{1} + b_{2}O_{2})/b_{0}$). Seven real parameters stand against six observables. Two measures of the neutrino breaking are quoted: $|b_{0}|$, the coefficient of the reference direction as the Lemma quotes it, and the operator norm $\|B\|$. Write $D(b) = b_{0}b_{1}^{2} + (b_{1} - 2b_{2})^{2}$.

\emph{The stored windows.} $m_{\mu}/m_{\tau} \in (0.0594, 0.0596)$ (\claimref{synthesis.theta23-at-s3-s2-direction}); $m_{e}/m_{\mu} \in (0.00483, 0.00484)$, which contains the stored $0.06955^{2}$; $\sin^{2}\theta_{12} \in [0.275, 0.345]$, and $\sin^{2}\theta_{23}$, $\sin^{2}\theta_{13}$ in the pair of windows of one analysis of Fact \claimref{synthesis.imported-nufit-6-oscillation-parameter-ranges} for the ordering in question, never the union of several: for normal ordering $[0.430, 0.596]$ with $[0.02023, 0.02376]$ (the first analysis) or $[0.435, 0.585]$ with $[0.02030, 0.02388]$ (the second); for inverted ordering $[0.437, 0.597]$ with $[0.02053, 0.02397]$ or $[0.440, 0.584]$ with $[0.02060, 0.02409]$; $\Delta m^{2}_{21} \in (7.3, 7.7) \times 10^{-5}$ eV$^{2}$ and $\Delta m^{2}_{31} \in (2.45, 2.55) \times 10^{-3}$ eV$^{2}$ (\claimref{neutrino.rank-one-seesaw-ordering-sum-double}; for inverted ordering the second window is applied to $m_{2}^{2} - m_{3}^{2}$). A parameter point \emph{fits} an ordering if both charged ratios lie in their windows, the three squared sines lie in the windows of at least one analysis of that ordering, and some scale $d^{2}/|\alpha|$ puts both splittings in theirs; a statement about a mass of a fitting point holds at every such scale. Clauses (iv) to (vii) are statements of existence at the listed points and nothing more: no region is searched and no interval of masses is shown to be covered. \emph{Standing of Premise (H).} The threshold of Premise (H) (\claimref{neutrino.h-second-stage-hierarchical}) is a lightest mass of $0.1$ meV; it is used here as a threshold that is tested and is not assumed. The cited Proposition \claimref{neutrino.rank-one-seesaw-ordering-sum-double}, inside which (H) is stated, is used only for the two splitting windows above, which it quotes from the data; none of its clauses and none of the premises it rests on enters any step, so the clauses below hold whether or not (H) does.
\begin{enumerate}
\item[(i)] \emph{(Product of the light masses.)} $\det(\J + B) = -D(b)$, and $m_{\nu} = \frac{d^{2}}{\alpha}\bigl(B\Pi B + \frac{1}{3\rho}\,q\,q^{\mathsf T}\bigr)$ with $q = (\J + B)u'$ has $\det m_{\nu} = d^{6}D(b)^{2}/(\alpha^{2}M_{3})$. Hence
\[
m_{1}m_{2}m_{3} \;=\; \frac{d^{6}}{\alpha^{2}|M_{3}|}\,\bigl(b_{0}b_{1}^{2} + (b_{1} - 2b_{2})^{2}\bigr)^{2} ,
\]
and likewise $m_{e}m_{\mu}m_{\tau} = |c|^{3}\,|a_{0}a_{1}^{2} + (a_{1} - 2a_{2})^{2}|$.
\item[(ii)] \emph{(The locus of a massless lightest state.)} The lightest mass vanishes exactly when $D(b) = 0$. If $b_{0} > 0$, the sign of the stored perturbative instance, this happens only for $b_{1} = b_{2} = 0$ (no second stage, where the massless state is $(1,-1,0)$ and $\theta_{12} = \theta_{13} = 0$ unless the charged leptons supply them). If $b_{1} \neq 0$ it happens exactly on $b_{0} = -(1 - 2b_{2}/b_{1})^{2} \le 0$, and the massless state is $v = (b_{1}b_{2} + b_{1} - 2b_{2},\; b_{1}b_{2} - b_{1} + 2b_{2},\; -b_{1}^{2})$. Conversely, for every $v$ with $v_{1} \neq v_{2}$ and $v_{3} \neq 0$ there is exactly one $B$ with $(\J + B)v = 0$: with $s = v \cdot u'$,
\[
b_{0} = -\frac{s^{2}}{v_{3}^{2}},\qquad b_{1} = -\frac{2s}{v_{1} - v_{2}},\qquad b_{2} = \frac{s\,(v_{1} + v_{2})}{v_{3}(v_{1} - v_{2})} ,
\]
so a massless lightest neutrino fixes the Dirac breaking from its family vector, and its size is $|b_{0}| = (v \cdot u')^{2}/(v \cdot e_{3})^{2}$.
\item[(iii)] \emph{(A bound on the hierarchy for $\rho > 0$.)} If $\rho > 0$ and $\|B\| < 3$, the two largest light masses satisfy $m_{\mathrm{mid}}/m_{\max} \le \rho\,\|B\|^{2}/(3 - \|B\|)^{2}$. In normal ordering the stored splittings give $m_{2}/m_{3} > 0.169$, so every point with $\rho > 0$ and $\|B\| < 3$ that fits in normal ordering has $\rho\,\|B\|^{2} > 0.169\,(3 - \|B\|)^{2}$: the product of $M_{3}/\alpha$ with the squared norm of the breaking is at least $0.676$ when $\|B\| \le 1$, and $\|B\| > 0.038$ when $M_{3}/\alpha \le 10^{3}$.
\item[(iv)] \emph{(Premise (H) is attainable without a $120$, on each sign of $M_{3}/\alpha$.)} Each of the following six points $(a_{0}, a_{1}, a_{2};\, b_{0}, b_{1}, b_{2};\, \rho)$ fits in normal ordering with lightest mass at most $0.1$ meV ((a), (d), (e) inside both normal-ordering analyses, (b), (c) inside the second, (f) inside the first):
\begin{itemize}
\item[(a)] $(-\tfrac{48939}{200000}, -\tfrac{92249}{10^{6}}, -\tfrac{35593}{500000};\; -\tfrac{66049}{160000}, \tfrac45, \tfrac{143}{1000};\; -\tfrac{489}{25})$: $D = 0$, the lightest mass is exactly zero, $\|B\| < 0.85$, and the sum of the masses lies between $58.0$ and $59.3$ meV, the floor;
\item[(b)] $(-\tfrac{117}{500000}, -\tfrac{642267}{10^{6}}, -\tfrac{6167}{20000};\; -\tfrac{7}{100}, \tfrac{363}{400}, \tfrac{7161}{25000};\; -\tfrac{4691}{1000})$: negative $\rho$, $|b_{0}| = 0.07$;
\item[(c)] $(-\tfrac{123099}{500000}, -\tfrac{80181}{10^{6}}, -\tfrac{62509}{10^{6}};\; -\tfrac{13251}{50000}, \tfrac{25481}{50000}, \tfrac{5957}{50000};\; -\tfrac{20299}{500})$: negative $\rho$, $\|B\| < 0.57$;
\item[(d)] $(-\tfrac{141941}{10^{6}}, \tfrac{366129}{10^{6}}, \tfrac{252897}{10^{6}};\; -\tfrac14, \tfrac{5567}{50000}, \tfrac{4379}{20000};\; 10^{4})$: positive $\rho$, $|b_{0}| = 0.25$, $\|B\| < 0.47$;
\item[(e)] $(-\tfrac{142321}{10^{6}}, \tfrac{365381}{10^{6}}, \tfrac{126237}{500000};\; -\tfrac{18}{25}, \tfrac{31611}{100000}, \tfrac{62497}{100000};\; 10^{3})$: positive $\rho$, $|b_{0}| = 0.72$;
\item[(f)] $(-\tfrac{1787}{12500}, -\tfrac{72961}{200000}, -\tfrac{31529}{125000};\; \tfrac{94053}{10^{6}}, \tfrac{40741}{10^{6}}, \tfrac{79837}{10^{6}};\; 158991)$: $b_{0} > 0$, where by (ii) the lightest mass cannot vanish; it is below $0.04$ meV.
\end{itemize}
In every one of them the charged-lepton matrix has $a_{0} < 0$, and $\|B\|^{2}\,|M_{3}/\alpha| > 4$ (its least value, at (b), lies between $4.69$ and $4.70$), so none of them is at the order of the Lemma; at (a) the Lemma's order would give $m_{1}/m_{2}$ between $0.166$ and $0.167$, where the exact value is zero.
\item[(v)] \emph{(Fitting points with a lightest mass that is not small.)} Each of the following three points fits in normal ordering. The point $(-\tfrac{33001}{156250}, -\tfrac{583413}{2000000}, -\tfrac{779997}{10^{7}};\; \tfrac{675633}{2000000}, \tfrac{1657793}{5000000}, -\tfrac{1347787}{2500000};\; \tfrac{144788387}{10^{7}})$, with $\|A\| < 1$ and $\|B\| < 1$, has lightest mass between $25.8$ and $26.0$ meV and sum above $109.0$ meV. The point $(-\tfrac{315899}{1250000}, \tfrac{62663}{10^{7}}, \tfrac{67937}{5000000};\; \tfrac{94417}{125000}, \tfrac{2587089}{2000000}, \tfrac{592227}{10^{7}};\; -\tfrac{17629327}{2000000})$, with $\|A\| < 1$ and $1 < \|B\| < 1.31$, has lightest mass above $47.5$ meV and sum above $165.0$ meV. Both lie inside the first normal-ordering analysis only, close to two of its edges ($\sin^{2}\theta_{12} = 0.3440$, $\sin^{2}\theta_{23} = 0.5955$). On the stored charged-lepton branch, the point $(\tfrac{286223}{10^{6}}, -\tfrac{169}{4000}, -\tfrac{5217}{250000};\; -\tfrac{13289}{500000}, -\tfrac{3321}{62500}, -\tfrac{13861}{500000};\; -\tfrac{41659}{20})$ lies inside both normal-ordering analyses with $\|B\| < 0.073$, lightest mass between $2.7$ and $2.9$ meV and sum between $61.3$ and $62.6$ meV.
\item[(vi)] \emph{(Inverted ordering.)} The mixing matrix of the texture is real, so $\sin\delta_{CP} = 0$ whenever the three angles are nonzero. The stored three-sigma ranges of $\delta_{CP}$ for inverted ordering, $[201^{\circ}, 348^{\circ}]$ and $[201^{\circ}, 335^{\circ}]$ (the same Fact), contain neither $180^{\circ}$ nor $360^{\circ}$, so no point of the texture fits in inverted ordering once that range is counted; the ranges for normal ordering contain both. With the phase range set aside, the point $(-\tfrac{27917}{500000}, -\tfrac{514519}{10^{6}}, -\tfrac{319117}{10^{6}};\; -\tfrac{41939}{100000}, \tfrac{47057}{100000}, \tfrac{4617}{25000};\; -\tfrac{22383}{1000})$ fits in inverted ordering (inside the second inverted-ordering analysis), with lightest mass between $16.7$ and $17.1$ meV and sum above $120$ meV.
\item[(vii)] \emph{(Lightest mass at most $0.1$ meV at $\|B\| > 1$: on the stored charged-lepton branch, and at $M_{3}/\alpha = 66$.)} Each of the following two points fits in normal ordering with lightest mass at most $0.1$ meV. The point $(\tfrac{35821}{125000}, -\tfrac{21127}{500000}, -\tfrac{20587}{10^{6}};\; -\tfrac{1921469}{500000}, \tfrac{390047}{500000}, \tfrac{94019}{100000};\; -3)$ lies on the stored charged-lepton branch ($a_{0} = 0.286568$, $\|A\| < 0.29$, the charged-lepton eigenvalue signs of the stored-branch point of (v)) and inside both normal-ordering analyses, with $4.27 < \|B\| < 4.28$, lightest mass at most $0.07$ meV and sum between $58.2$ and $58.7$ meV. The point $(-\tfrac{252843}{10^{6}}, -\tfrac{7087}{500000}, \tfrac{769}{200000};\; -\tfrac{95441}{100000}, \tfrac{18813}{50000}, \tfrac{471707}{10^{6}};\; 66)$ has $\rho = 66$, the ratio of the stored perturbative instance, and lies inside the first normal-ordering analysis, with $a_{0} < 0$, $1.32 < \|B\| < 1.33$, lightest mass at most $0.09$ meV and sum between $58.9$ and $59.2$ meV. So neither the stored charged-lepton branch nor the ratio $66$ excludes a lightest mass of at most $0.1$ meV; both points have $\|B\| > 1$.
\end{enumerate}
\emph{What follows for Premise (H).} By (iv) the premise is not excluded by the absence of a $120$ beyond the order of the Lemma: the stored exclusion (\claimref{synthesis.no-120-excludes-hierarchical-second-stage}) is a statement at that order, which needs $\|B\|^{2}\,|M_{3}/\alpha|$ small, and at every point of (iv) that product is above $4$; so the two do not contradict each other. By (v) the premise is not forced either: the same texture has fitting points with lightest mass $2.8$, $25.9$ and, at $\|B\| = 1.30$, $47.6$ meV. So (H) selects a region of the texture; by (ii) the lightest mass vanishes exactly when $b_{0}b_{1}^{2} + (b_{1} - 2b_{2})^{2} = 0$, which with a second stage present needs $b_{0} \le 0$. Without (H) the texture has fitting points with the sum of the masses at the floor ($58.0$ to $59.3$ meV, point (a)), between $61.3$ and $62.6$ meV, above $109.0$ meV, and above $165.0$ meV at $\|B\| = 1.30$; that every value between is taken is not proved. Over these points the mass sum of Proposition \claimref{neutrino.rank-one-seesaw-ordering-sum-double}(2) is a lower bound, reached at (a), and not a value. The boundary of the region is not determined here; by (vii) it is not confined to the charged-lepton branch with $a_{0} < 0$ nor away from $M_{3}/\alpha = 66$ once $\|B\|$ exceeds one. By decision of 30 December 2026 Premise (H) is stored as the choice of that region (\claimref{neutrino.h-second-stage-hierarchical}, version 2), with its extent labelled computed and not certified; of the twelve certified points of this entry the six of (iv) and the two of (vii) lie in it, and the three of (v) and the one of (vi) do not.

## technical
The question is whether the neutrino paper's Premise (H), that the lightest neutrino is nearly massless, is forced, excluded or chosen once the second stage of the breaking is switched on without a $120$. The texture is the stored one: a democratic matrix plus a first stage along the third family plus the most general real symmetric second stage odd under the exchange of the first two families, in the charged-lepton and Dirac neutrino matrices, with the stored Majorana matrix.

Three exact statements organise the answer. The product of the three light masses is a perfect square, $d^{6}D^{2}/(\alpha^{2}|M_{3}|)$ with $D = b_{0}b_{1}^{2} + (b_{1} - 2b_{2})^{2}$, because the determinant of the Dirac texture is $-D$. So the lightest mass vanishes exactly on the surface $D = 0$; with $b_{0} > 0$, the sign of the stored perturbative instance, that happens only with no second stage, and with a second stage present it needs $b_{0} \le 0$, with the breaking fixed by the family vector of the massless state. For positive $M_{3}/\alpha$ the hierarchy of the two heavier masses is bounded by $\rho\|B\|^{2}/(3 - \|B\|)^{2}$, so on every point with $\|B\| \le 1$ and positive $M_{3}/\alpha$ that fits the data in normal ordering the product of $M_{3}/\alpha$ with the squared norm of the breaking is above $0.67$.

Existence is then settled at points, and only at points, by instances with rational parameters, each certified by exact rational arithmetic (eigenvalue counts by the law of inertia, mixing elements as traces of eigenprojectors over rational intervals): a point with an exactly massless lightest state, points with lightest mass below $0.1$ meV on each sign of $M_{3}/\alpha$ and with $b_{0}$ positive, points with lightest mass $25.9$ meV (breaking norm below one) and $47.6$ meV (norm $1.30$), a point on the stored charged-lepton branch with a neutrino breaking of norm $0.07$ and lightest mass $2.8$ meV, an inverted-ordering point, and two points with lightest mass below $0.1$ meV at breaking norm above one, on the stored charged-lepton branch (norm $4.27$, $M_{3}/\alpha = -3$) and at $M_{3}/\alpha = 66$ (norm $1.32$). The texture is real, so its mixing matrix has $\delta_{CP}$ equal to $0$ or $180^{\circ}$, which the stored three-sigma range for inverted ordering excludes and the one for normal ordering allows. A point counts as fitting only inside one single analysis of the imported global fit for its ordering.

So (H) is a choice of region in this texture, and since 30 December 2026 it is stored as that choice: the stored exclusion without a $120$ holds at the order of the breaking lemma, which needs the product of $|M_{3}/\alpha|$ with the squared norm of the breaking small, and that product is above $4$ at every certified point with a nearly massless lightest state. Nothing here uses (H); the pinned neutrino-paper proposition supplies only the two splitting windows. The boundary of the region is not proved, and no range of the mass sum is proved to be covered, only the values at the certified points; the figures of a global floating-point search are in the record of this entry and are labelled as computed. The six certified points of (iv) with lightest mass below $0.1$ meV have a negative first-stage coefficient in the charged-lepton matrix, the opposite of the stored $\delta_{c} = +0.286$ of the perturbative instance; on the stored branch the search finds no lightest mass below $0.66$ meV at $\|B\| \le 1$ (the value is reached at that edge), which is computed and not proved. The limit on the norm matters: beyond it the certified points of (vii) have lightest mass below $0.1$ meV on the stored branch and at the stored ratio $66$.

\emph{Decision of 30 December 2026.} Premise (H) is now stored as the choice of that region (\claimref{neutrino.h-second-stage-hierarchical}, version 2), with its extent labelled computed and not certified. Of the twelve certified points of this entry, the eight with lightest mass at most $0.1$ meV (the six of (iv) and the two of (vii)) lie in the region and the other four do not. This entry still uses the premise nowhere.

## lay
The neutrino paper assumes that the lightest of the three neutrinos weighs almost nothing. An earlier result showed that, in the simplest approximation and without one optional ingredient (called a 120), that assumption clashes with a measured mixing angle. This entry asks what happens when the approximation is dropped and the mass pattern is worked out exactly. The answer is that the assumption is neither forced nor forbidden. There are exact choices of the pattern's seven numbers that reproduce all six measured quantities and make the lightest neutrino exactly massless, and other choices that reproduce the same six quantities with a lightest neutrino of 26 thousandths of an electronvolt, or 48 if the pattern is distorted a little more. A simple formula says where the massless cases sit. So the assumption picks out a region of possibilities and is not a consequence of anything else. Without it this pattern does not fix the total neutrino mass: the exact examples found have totals at the smallest possible value, a little above it, and at about two and three times it. These are single examples; the full range of possibilities was explored by computer search only and is not proved. The pattern also allows the other ordering of the masses only if one ignores a measured range for a phase that this pattern cannot produce.

## one-liner
On the real texture with no $120$, $m_{1}m_{2}m_{3} = d^{6}(b_{0}b_{1}^{2} + (b_{1} - 2b_{2})^{2})^{2}/(\alpha^{2}|M_{3}|)$, so the lightest mass vanishes exactly when $b_{0}b_{1}^{2} + (b_{1} - 2b_{2})^{2} = 0$, which with a second stage present needs $b_{0} \le 0$; certified rational points (existence at points, no region certified) fit the stored windows of a single normal-ordering analysis with lightest mass zero, below $0.1$ meV on each sign of $M_{3}/\alpha$ (also, at breaking norm above one, on the stored charged-lepton branch and at $M_{3}/\alpha = 66$), and at $2.8$, $25.9$ and (at breaking norm $1.30$) $47.6$ meV, so Premise (H), which is not assumed, is neither forced nor excluded beyond the breaking lemma's order, and inverted ordering fits only if the stored range of $\delta_{CP}$ is set aside.
