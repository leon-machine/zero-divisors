---
id: singularity.q-joint-quasi-freeness-s-wave
kind: claim
version: 4
title: '(Q): the s-wave weights at the half-integer offset (joint quasi-freeness derived)'
status: postulate
region: singularity
subject: thermality
tags: [thermal-premises, car-algebra]
proposed_by:
  kind: extraction
  session: pilot-2026-10-20
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: 'idea, direction and review'
- name: Claude Fable 5
  role: mathematics and drafting
  source: authorship disclosure of T05, deposited version
- name: Leon Butler
  role: 'decision of 4 December 2026 (DQ): the state clause marked derived, the premise content the weight clause alone, the sentence ''adopted as a consequence of'' corrected'
  version: 4
  source: maintainer pass 2026-12-04
- name: Claude Fable 5.2
  role: 'maintainer pass, version 4: the two clauses separated, the state clause cited from the split of (Q) under the edge premise and the window reading, the weight clause stated as the grading at one period, the offset paragraph corrected'
  version: 4
  source: maintainer pass 2026-12-04
amendments:
- version: 4
  kind: restatement
  defect: 'the state clause was premised although it is a theorem given the edge premise and the window reading; and the formal level said the half-integer offset is adopted as a consequence of the boost-weight reading, whereas that reading fixes the numbers as relaxation rates of the exterior state and matches one value only (the sign at one period), the carrying of the numbers as real weights of a thermal array being an independent choice'
review: typed
about:
- obj.singularity.geometric-modular-condition-g
lineage:
  motivated_by:
  - synthesis.q-splits-maximum-entropy-affine-weights
  - synthesis.half-integer-weight-array-carries-half-ln2
  - synthesis.positive-null-energy-gives-r-premises
  - synthesis.split-of-q-under-the-edge-premise-and-the-window-reading
locators:
  paper: T05
  number: Premise 8.1
  label: prem:quasifree
  line: 2008
extraction:
  maintainer_pass_2026_12_04:
    by: maintainer-2026-12-04
    date: '2026-12-04'
    note: 'Version 3 -> 4, at Leon''s decision of 4 December 2026 (DQ). (a) The statement is separated into a state clause, marked derived, and a weight clause, which is now the premise''s whole content. The state clause is a theorem given synthesis.premise-boundary-state-regular-at-the-edge and synthesis.premise-window-reading-of-the-atom-ladders (synthesis.split-of-q-under-the-edge-premise-and-the-window-reading, clause (i)); it is kept in the statement for the results that cite (Q) for it. A postulate carries no edges, so this dependence is recorded in the text only: of the nine results that assume (Q), three have neither premise in their past cone (dark-energy.imported-s-wave-current-algebra, hawking.imported-s-wave-bosonic-sector, singularity.bosonisation-bridge-s-wave-sector) and use the state clause; when their pins are moved they should either carry the two premises or say that they take the state clause as assumed. (b) The weight clause is worded as decided: the phase flow of the s-wave array at Killing time 2 pi/kappa acts as the grading. The text says what the sentence gives alone (every weight in kappa(Z + 1/2)) and what it gives within the stored affine law (the displayed weights, the pair (2 pi/kappa, -1)). (c) The sentence of version 3 that the offset is ''adopted as a consequence of'' the boost-weight reading is corrected, at the strength the referee of the split result set: the one-period identification of version 3 is a decision, compatible with the Gibbs state, and is not called wrong; what is corrected is ''consequence'': the reading fixes the numbers as relaxation rates and cannot be extended from one period to all times (that extension gives the filled sea), and the weight clause is independent of the other hypotheses. The note of 23 October 2026 below keeps its wording as the record of that date. Moving the weight clause to a postulate of its own, so that (Q) would be proved given it, was not done (it is the cleaner form and a further decision). Status postulate kept; the title names the remaining content.'
  maintainer_pass:
    by: maintainer-2026-10-23
    date: '2026-10-23'
    note: >-
      Version 3 (Leon's decision of 23 October on the array offset): the weight clause's offset becomes
      kappa(k + 1/2), the sea level midway between two sites, adopted as a consequence of reading the array's
      modes as the discretised modes of the field theory's spinor fields on the horizon's light rays (boost
      weight 1/2) in the state that (N+) (synthesis.n-plus-null-ground-state) selects, not as a bare premise; the reading is a decision, not a
      derivation (the stored premises leave the offset free, synthesis.q-splits-maximum-entropy-affine-weights
      (iv)). The paragraph on the zero-weight mode k = 0 is replaced (the array has none), the statement
      records that the joint KMS part's continuum form follows from (N+)
      (synthesis.positive-null-energy-gives-r-premises (ii), (iii)), and the consequences of the offset are
      stated at the strength of the stored results. The source's Premise 8.1 (weights kappa k) is kept as
      source_formal and is version 2; results computed under kappa k (the residue value 0.3470, the
      zero-mode charge doublet, the one-channel-per-mode count) refer to version 2 and carry notes saying so.
  maintainer_pass_2026_11_07:
    by: ai-maintainer-pass
    note: >-
      Leon's decision of 7 November (a note, the premise unchanged): the half-integer offset kappa(k + 1/2) of the
      weight clause appears exactly as the band centre when the null momentum of a horizon generator is compressed
      to band modes of width Delta, whose weights are Delta(k + 1/2)
      (synthesis.exact-window-sugawara-identity-and-luttinger-normal-modes-of-tower-density-waves (iii)). The
      compression is not invariant under the null translations, so this is a second reading of the offset beside
      the boost-weight reading of version 3, not a derivation of it.
  maintainer_pass_2026_10_22:
    by: ai-maintainer-pass
    note: 'Folded-state-selection (R) fix: the formal level''s (R) now carries a claimref to T05''s premise singularity.r-regularity-fixed-locus, so it is not read as the folded note''s regularity premise.'
  source_formal: "In the stationary idealisation of the boundary modes, and for this step alone, the joint state of the mode array is taken to be the gauge-invariant quasi-free state with the marginal data that (P) and (R) fix unconditionally (Theorem \\claimref{singularity.rate-discharge-hypothesis-iii}, Corollary \\claimref{singularity.chains-state-class-stability}): writing $\\psi_k$ for the fermion modes of the array of Theorem \\claimref{singularity.bosonisation-bridge-s-wave-sector} below, its two-point function is $\\langle \\psi^\\dagger_k \\psi_l \\rangle = \\delta_{kl}\\,n_k$, and every higher correlation function factorises by Wick's theorem, so that all connected correlators vanish and the joint state is KMS at $\\beta = 2\\pi/\\kappa$ for the joint modular flow. The mode weights are assigned linearly, $\\omega_k = \\kappa k$, with the array's sea level at $k = 0$: the weights $\\omega_k$ of Definition \\claimref{obj.singularity.geometric-modular-condition-g} are fixed nowhere in the framework, and the linear assignment is the s-wave reduction's convention, adopted here as part of the premise. The $k = 0$ mode carries $\\omega_0 = 0$ and is the one mode at which (R) carries no temperature: the gluing equation of Theorem \\claimref{singularity.rate-discharge-hypothesis-iii} becomes $n_0 = 1 - n_0$ independently of the period, so it fixes $n_0 = \\tfrac12$ but says nothing about $\\beta$; (Q)'s sea-level convention agrees with that value and additionally fixes the weight. At this one mode three results of Section \\ref{subsec:selection} need, and carry, their own local scopes: Theorem \\claimref{singularity.descended-form-state-independent}'s Gibbs form loses uniqueness there always, and existence unless $p_0 = \\tfrac12$, the value the degenerate gluing forces for the chain's state but not for an arbitrary one; Corollary \\claimref{singularity.universality-temperature-under-g}'s nonzero-weight clause excludes the mode outright; and Theorem \\claimref{singularity.rate-discharge-hypothesis-iii}'s boundary-case clause is scoped to $\\omega \\neq 0$, the tracial marginal being at $\\omega_0 = 0$ exactly the one the gluing fixes."
  env: premise
  context_refs:
  - singularity.bosonisation-bridge-s-wave-sector
  - singularity.chains-state-class-stability
  - singularity.descended-form-state-independent
  - singularity.rate-discharge-hypothesis-iii
  - singularity.universality-temperature-under-g
  typing:
    by: ai-typing-pass
    note: "Postulate with no derivation; its context references (the rate theorem, state-class corollary, bosonisation bridge and others) are scope remarks, not premises, so no edges were added."
---

## formal
\emph{Premise (Q), in two clauses.} The statement concerns the stationary idealisation of the boundary modes and the s-wave mode array $\{\psi_{k}\}_{k \in \Z}$ of Theorem \claimref{singularity.bosonisation-bridge-s-wave-sector}. Since version 4 (4 December 2026) its state clause is marked derived and its premise content is the weight clause alone.

\emph{State clause (derived; not premise content).} The joint state of the mode array is the gauge-invariant quasi-free state with the marginal data that (P) (\claimref{singularity.p-univalence}) and (R) (\claimref{singularity.r-regularity-fixed-locus}) fix (Theorem \claimref{singularity.rate-discharge-hypothesis-iii}, Corollary \claimref{singularity.chains-state-class-stability}): its two-point function is $\langle \psi^\dagger_k \psi_l \rangle = \delta_{kl}\,n_k$, and every higher correlation function factorises by Wick's theorem, so that all connected correlators vanish and the joint state is KMS at $\beta = 2\pi/\kappa$ for the joint modular flow. This clause is a theorem given Premise (H$_{E}$) (\claimref{synthesis.premise-boundary-state-regular-at-the-edge}) and the window reading of the ladders (\claimref{synthesis.premise-window-reading-of-the-atom-ladders}): under them the state of the ladders of any orthonormal family of exterior modes is gauge-invariant, quasi-free and even, and for window modes of pairwise disjoint windows it is the product of its marginals, each satisfying the relation of (R) at the period $2\pi/\kappa$, and is the unique KMS state at $\beta = 2\pi/\kappa$ of the ladders' phase flow at the weights the modes have (Theorem \claimref{synthesis.split-of-q-under-the-edge-premise-and-the-window-reading}(i), an assembly of stored clauses). The product form and the diagonal two-point function are derived there, from stationarity and the disjointness of the windows; quasi-freeness comes from the class of the state under (H$_{E}$), which in the two-point and normality forms of its edge condition is itself a conclusion. The clause is kept in this statement so that results which cite (Q) for it keep it; it holds given those two premises, not given nothing. This entry is a postulate and carries no edges, so a result that takes the state clause from here and does not otherwise rest on (H$_{E}$) and the window reading holds given them as well, and should say so.

\emph{Weight clause (the premise).} \emph{The phase flow of the s-wave array at Killing time $2\pi/\kappa$ acts as the grading}, $\psi \mapsto -\psi$. Taken alone the sentence holds exactly when every weight lies in $\kappa(\Z + \tfrac12)$, in every state of the array; it does not say that the weights are evenly spaced or that each occurs once. Read within the affine law of the stored split of (Q), where the weights are $\omega_{k} = ck + d$, each once, and the array's flow first returns to a sign at the time $2\pi/c$, the identity or the grading according to the offset class (Theorem \claimref{synthesis.q-splits-maximum-entropy-affine-weights}(ii), (iv)), it says that this time is $2\pi/\kappa$ and that the sign there is $-1$: the pair (recurrence length of real Killing time, sign at one recurrence) $= (2\pi/\kappa, -1)$ of Theorem \claimref{synthesis.split-of-q-under-the-edge-premise-and-the-window-reading}(iv). The weights are then evenly spaced with the array's sea level midway between two sites,
\[
\omega_k = \kappa\bigl(k + \tfrac12\bigr), \qquad k \in \Z ,
\]
so that no mode has zero weight and the weights are symmetric under the particle-hole relabelling $k \mapsto -1-k$. In the window reading the clause selects, among the families of window modes that satisfy every other hypothesis, those whose effective weights are these.

\emph{What is and is not forced (corrected at version 4).} The weights $\omega_k$ of Definition \claimref{obj.singularity.geometric-modular-condition-g} are fixed nowhere else in the framework: given (P), (R) and the state clause, an affine law $\omega_k = ck + d$ is what the currents' being normal modes of the boost flow requires, particle-hole symmetry leaves exactly two offset classes, $d = 0$ and $d = c/2$, and the slope is free (Theorem \claimref{synthesis.q-splits-maximum-entropy-affine-weights}(ii), (iv)). Version 3 said that the class $d = c/2$ is ``adopted as a consequence of'' reading the array's modes as the discretised modes of the field theory's spinor fields on the horizon's light rays, $\psi(u) \mapsto e^{\kappa t/2}\psi(e^{\kappa t}u)$, of boost weight $\tfrac12$. The accurate statement is this. (i) The \emph{numbers} $\kappa(k + \tfrac12)$, $k \ge 0$, are forced by Premise (H$_{E}$) with no choice, each once and with the offset equal to the boost weight: they are the rates at which the exterior state's correlation decays in real Killing time, equivalently its frequencies around the period $2\pi/\kappa$ of imaginary Killing time (Theorem \claimref{synthesis.split-of-q-under-the-edge-premise-and-the-window-reading}(ii)). (ii) Carrying them as \emph{real Killing weights of a thermally occupied array} is not a consequence of that reading; it is the weight clause, adopted by decision. The reading of version 3 identifies one value only, the array's flow at one period with the sign $R_{2\pi} = -1$ that a field of boost weight $\tfrac12$ has under a full turn of the regular Euclidean section (Proposition \claimref{state-selection.where-fermi-dirac-comes}; Theorem \claimref{synthesis.half-integer-weight-array-carries-half-ln2}). That one-period identification is a decision, as version 3 already recorded, and it is compatible with the Gibbs state: the sign at one period is a property of the weights and holds in every state of the array at this offset. (iii) The identification cannot be strengthened from one period to all times: if the array's real-time function is identified with the exterior function at imaginary Killing separation for all times, the array is in its filled sea, with every occupation $0$ or $1$, and not in the thermal state (clause (iii) of the same theorem). So within the reading the weight clause remains a choice. (iv) It is independent of everything else in sight: for every offset and every spacing there are families of window modes for which (H$_{E}$), the window reading, (P), (R) and the state clause all hold, and the weight clause holds for one of them (clause (v) of the same theorem). No datum of the wall at the exceptional set fixes the weights in units of $\kappa$ either. What would turn the clause into a theorem is a principle that selects the recurrence $(2\pi/\kappa, -1)$ of real Killing time; none of (H$_{E}$), (N$_{+}$), the window reading or the stored energy tests supplies one. On the continuum no real Killing time implements the grading, so the one-parameter group through the grading that this clause provides exists only given the clause; since the state clause takes its marginals from (P), that group cannot serve to derive (P) (Theorem \claimref{synthesis.univalence-of-killing-stationary-states-of-the-generator-modes}(vi)(c)).

\emph{On the continuum.} The joint KMS part of the state clause is not a separate assumption on the continuum mode space of a horizon's generators: there the exterior state is the continuum I-state at $\beta = 2\pi/\kappa$, jointly KMS and even, under Premise (H$_{E}$) (Theorem \claimref{synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge}(i), (ii)), and also under Premise \claimref{synthesis.n-plus-null-ground-state} (N$_{+}$) (Theorem \claimref{synthesis.positive-null-energy-gives-r-premises}(ii), (iii)). The stationary array statement here is its point-spectrum discretisation, on which (N$_{+}$) itself cannot be posed (part (iv) there). Neither premise gives the weight clause.

\emph{Consequences of the weight clause.} At these weights one array carries exactly $\tfrac12\ln 2$ at the Hawking temperature, given the classical theta-function identities, so under the entropy-matching hypothesis two arrays carry the capacity $\ln 2$ of one registered boundary mode with no zero-weight mode (Theorem \claimref{synthesis.half-integer-weight-array-carries-half-ln2}(i), (iii)); the current sector of one array is one oscillator tower, one helicity channel, at either offset (Theorem \claimref{synthesis.array-ln2-is-zero-mode-doublet-one-tower}(ii), (iv)), so one registered mode then corresponds to two arrays and two helicity channels. Since every mode has nonzero weight, the gluing equation of Theorem \claimref{singularity.rate-discharge-hypothesis-iii} fixes $\beta$ at every mode of the array, and the zero-weight scopes of Theorems \claimref{singularity.descended-form-state-independent}, \claimref{singularity.universality-temperature-under-g} and \claimref{singularity.rate-discharge-hypothesis-iii} do not arise on it. Results that use (Q) only through the state clause, at whatever weights the modes have (the product form, evenness, the relation of (R) on each mode), hold given (H$_{E}$) and the window reading alone; results that use the values $\kappa(k + \tfrac12)$ (the entropy $\tfrac12\ln 2$ of one array, the count of two arrays per registered mode) rest on the weight clause, and ``one counted unit is two arrays'' rests on it and on nothing else in (Q).

\emph{Versions 2 and 3.} The source states the weight clause as $\omega_k = \kappa k$ with the sea level at $k = 0$, one mode of zero weight at which the gluing equation fixes $n_0 = \tfrac12$ but not $\beta$: the pair $(2\pi/\kappa, +1)$. Results computed under that offset refer to version 2. Version 3 (23 October 2026) adopted the half-integer offset and stated both clauses as premise content; results that say ``(Q) version 3'' mean the weights $\kappa(k + \tfrac12)$ with the quasi-free state, which is this statement with its state clause read as assumed.

## technical
Premise (Q) has two parts. The first says that, in the stationary idealisation, the joint state of the mode array is the gauge-invariant quasi-free state with the marginals fixed by (P) and (R): $\langle \psi_k^\dagger \psi_l \rangle = \delta_{kl}\, n_k$, every higher correlation function factorising by Wick's theorem, the joint state KMS at $\beta = 2\pi/\kappa$. Since version 4 this part is marked derived: given the edge premise on the state of the horizon's light-ray modes and the window reading of the ladders, it is a stored theorem, an assembly of stored clauses. It is kept in the statement for the results that cite it, and it holds given those two premises.

The second part is the premise's whole content: the phase flow of the array at one period $2\pi/\kappa$ of Killing time is minus the identity on the fermions. Within the affine law that the stored split of (Q) derives, this fixes the weights $\omega_k = \kappa(k + \tfrac12)$: evenly spaced, the sea level midway between two sites, no mode of zero weight. These are the fermionic Matsubara frequencies at the Hawking temperature.

Version 3 said the half-integer offset was adopted as a consequence of reading the array's modes as discretised spinor fields of boost weight one half. That sentence is corrected. The numbers $\kappa(k + \tfrac12)$ are indeed forced, by the edge premise, as the decay rates of the exterior state's correlation in real Killing time, with the offset equal to the boost weight. What is not forced is carrying them as real weights of a thermally occupied array. The reading of version 3 matches one value, the sign after one period, which is a decision and is compatible with the thermal state; it cannot be extended to all times, because that extension gives the filled sea. And the weight clause is independent of the edge premise, the window reading, (P), (R) and the state clause together: window families with any offset and spacing satisfy all of those. A principle that would select the recurrence of length $2\pi/\kappa$ with sign $-1$ is not known.

With these weights one array carries exactly half of $\ln 2$ at the Hawking temperature, so two arrays carry one registered boundary mode's $\ln 2$, with no zero-weight mode, and since one array is one helicity channel, one registered mode then carries two. The source paper's weights $\kappa k$, with one zero-weight mode, are the premise's version 2.

## lay
This entry used to be one assumption with two parts. The first part said that, in an idealised steady state, the boundary modes are uncorrelated beyond what their individual thermal occupations already require. That part is no longer assumed: it follows from the series' assumption about the smoothness of the state on the horizon together with its reading of the 'atom' as modes on the horizon. The second part is what remains assumed. It fixes how much energy each mode carries: equally spaced energies, set half a step away from zero so that no mode has zero energy, which is the same as saying that after one thermal period every mode comes back as its own negative. The numbers themselves do appear in the horizon's state, as the rates at which its correlations fade; treating them as the energies of a set of thermally filled modes is a choice the series makes, and nothing else it assumes forces that choice. With it, two such arrays of modes hold exactly one bit of information between them.

## one-liner
Premise (Q), version 4: its content is the weight clause alone, that the phase flow of the s-wave array at Killing time $2\pi/\kappa$ acts as the grading, which within the stored affine law gives the weights $\omega_k = \kappa(k + \tfrac12)$; the state clause (the joint state is the quasi-free state with the marginals fixed by (P) and (R), KMS at $2\pi/\kappa$) is marked derived, a theorem given the edge premise and the window reading; the numbers are the exterior state's relaxation rates, carrying them as real weights of a thermal array is a choice independent of the other hypotheses, and the one-period reading of version 3 is a decision compatible with the Gibbs state that cannot be extended to all times.
