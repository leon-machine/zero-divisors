---
id: synthesis.imported-perturbative-gauge-invariance-and-physical-unitarity-of-causal-yang-mills
kind: claim
version: 1
title: 'Imported: perturbative gauge invariance and physical unitarity of causal Yang-Mills'
status: imported
region: synthesis
subject: quantum-fields
tags: [gauge-fields, scattering-amplitudes, classical-theorem]
proposed_by:
  kind: ai
  session: 2026-12-04-known-solutions
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Opus 5.5
  role: proposal and drafting
  source: run 2026-12-04-known-solutions
review: draft
imported_from:
- citation: 'T. Hurth, Nonabelian gauge theories: the causal approach, Ann. Phys. (N.Y.) 244 (1995), no. 2, 340--425; arXiv:hep-th/9411080.'
  key: Hurth1995
  locator: 'Sec. 2 (definition of nonabelian gauge invariance, eq. (2.12), and the inductive proof apart from distribution splitting), Sec. 6 (the splitting step, through the C-number identities of App. B), Sec. 4 (normalisability), Sec. 7 (physical unitarity: the physical subspace, eq. (7.45), and Theorem 7.2, eq. (7.71))'
  doi: 10.1006/aphy.1995.1117
outside_ga:
  kind: imported
  why: 'the theorem is quoted in its source''s operator formalism on the Fock space of the free asymptotic fields, with the source''s unit written as the field theory''s unit I_4 (U1); the source form is kept in source_formal'
extraction:
  open_problem: op.qft-non-abelian-gauge-fields
  note: >-
    Imported for op.qft-non-abelian-gauge-fields, whose first attack item is the interacting BRST charge of the
    Krein-form premise (synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields), clause (K4),
    interacting part. The store already imports the local construction (Duetsch and Fredenhagen 1999, for
    electrodynamics) and Hollands (2008, Yang-Mills on gravitational fields, observables as the cohomology of the
    interacting BRST differential) in clauses (iv) and (v) of
    synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products; neither is a
    statement about a scattering operator commuting with a charge on the free Krein Fock space, which is how (K4)
    is phrased. Overlap, not duplicate: clause (v) of that Fact (Hollands) already imports, for Yang-Mills with flat
    spacetime included, a conserved interacting BRST current and a nilpotent interacting BRST charge with the
    observables as its cohomology, so the nilpotent interacting charge of (K4) is imported there for pure
    Yang-Mills; what this Fact adds is the scattering-operator statement (gauge invariance through the free charge
    and physical unitarity), with Dirac fermions. Read against (K4): in the causal construction the charge of (K4) can be taken to be the free charge
    itself (all higher terms zero), and the scattering operator commutes with it up to divergence terms. Looked up
    in this session (4 December 2026): the arXiv abstract page of hep-th/9411080 (perturbative Yang-Mills in four
    dimensions in the causal Epstein-Glaser method, with free fields only; gauge invariance defined through the free
    asymptotic fields alone; proofs of nonabelian gauge invariance and of the physical unitarity of the S-matrix to
    all orders), its DOI 10.1006/aphy.1995.1117, and the OSTI record (Annals of Physics (New York) 244, issue 2);
    the full text on ar5iv: the section titles, the definition of Q with the two-sided time derivative and Q^2 = 0,
    the operator condition (2.12), the Feynman-gauge field commutators (2.3), Dirac fermions included, the switching
    function g never taken to 1 in that paper (the adiabatic limit is referred to other work and called the
    infrared problem), the physical subspace (7.45) as the states with Q alpha = 0 and no unphysical quanta, and
    Theorem 7.2 (7.71a) as the statement that the n-point distributions of (P S P)^{-1} ((7.69), (7.70)) equal
    P T_n^+ P up to divergence terms, and (7.71b) S_P^{-1} = S_P^+ up to divergences, a statement about formal power
    series; at second order only the four-gluon term is generated (Ch. 3(b)), and the first-order coupling (2.2) is
    an input; normalisability is Theorem 4.1. The fermions couple by a vector current (no chiral coupling). The page
    range 340--425 was confirmed against the ACNP journal index (Annals of Physics 244 (2), 1995). Not confirmed
    from the text: the full statement of the inductive splitting step of Sec. 6 (read only at the level of its section
    title and introduction). What this Fact does not give: chiral couplings (the fermions are Dirac fermions with a vector-like coupling, so the anomaly question of the series' chiral content is outside it); scalar matter (the series' two doublets, the 't Hooft
    gauge; the causal electroweak construction of Duetsch and Scharf is cited from memory and not imported); the
    adiabatic limit for massless fields; anything beyond formal series; a gravitational background (Hollands, clause
    (v) of the extension Fact, covers that, as cohomology of observables). The identification of the source's free
    charge with the store's one-quantum charge (clause (i) of the restated form) is the restatement step: on a
    gluon of null momentum k and polarisation u, [Q, a(u)] is proportional to (k.u) times a ghost, which is the
    stored Q_1 u = -(k.u)c up to the normalisation of the ghost modes, fixed in the store by the free Krein-form
    theorem (synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy). A derived entity,
    synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level, now
    proves clause (ii) at first order and at second order on tree level in the spacetime algebra (cited by mention,
    not pinned). No
    check: imported. Decision for Leon: accept this import.
  source_formal: 'Perturbative SU(N) Yang-Mills theory with Faddeev-Popov ghosts and Dirac fermions in 3+1 dimensions, Feynman gauge, constructed in the causal (Epstein-Glaser) method as S(g) = 1 + sum_n (1/n!) int T_n(x_1, ..., x_n) g(x_1)...g(x_n), g a Schwartz test function, on the Fock space of free fields with indefinite metric. With Q = int d^3x (partial_nu A_a^nu) <->partial_0 u_a, Q^2 = 0, the generator of the linear (abelian) BRS transformations of the free fields, gauge invariance is [Q, T_n(x_1, ..., x_n)] = i sum_l partial^{x_l}_mu T^mu_{n/l}(x_1, ..., x_n) (2.12), and holds to all orders; the four-gluon coupling is generated by it at second order (T_1 of (2.2), the cubic gauge and ghost terms and the vector current of the fermions, is an input); the theory is normalizable (Theorem 4.1). With F_phys = {alpha : Q alpha = 0, N alpha = 0} (7.45), N the number operator of the unphysical particles, and P its projection, T~_n^{P} = P T_n^+ P up to divergence terms for all n, with T~_n^{P} the n-point distributions of (P S P)^{-1} ((7.69), (7.70); Theorem 7.2, (7.71a)), so S_phys = P S P satisfies S_phys^{-1} = S_phys^+ up to divergences ((7.71b)), which vanish formally in the adiabatic limit g -> 1; the limit is not taken.'
---

## formal
\emph{Source scope.} Perturbative Yang-Mills theory of $\su(N)$ with Faddeev-Popov ghosts and Dirac fermions on flat spacetime, in the Feynman gauge, constructed by causal perturbation theory (Fact \claimref{synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products}(i)) as the formal series $S(g) = 1 + \sum_{n}\tfrac{1}{n!}\int T_{n}(x_{1}, \ldots, x_{n})\,g(x_{1})\cdots g(x_{n})$, $g$ a test function, on the Fock space of the free asymptotic fields with the indefinite form of the Feynman gauge; the unit is the field theory's $I_{4}$ \cite{Hurth1995}.
\begin{enumerate}
\item[(i)] \emph{(The free charge.)} $Q = \int d^{3}x\,\bigl((\nabla\cdot A_{a})\,\partial_{0}u_{a} - (\partial_{0}\nabla\cdot A_{a})\,u_{a}\bigr)$, with $u_{a}$ the ghost fields, satisfies $Q^{2} = 0$ and generates the linear BRST transformation of the free fields; on one gauge quantum of null momentum $k$ and polarisation $u$ it gives $(k\cdot u)$ times a ghost quantum, the one-quantum charge of the store up to the normalisation of the ghost modes.
\item[(ii)] \emph{(Perturbative gauge invariance.)} With the first-order coupling $T_{1}$ of the source (the cubic gauge and ghost terms and the vector-like Dirac coupling, an input; the ghost term is needed for the condition at first order), at every order $n$ the time-ordered products can be normalised in the distribution splitting so that $[Q, T_{n}(x_{1}, \ldots, x_{n})] = I_{4}\sum_{l}\partial^{x_{l}}_{\mu}T^{\mu}_{n/l}(x_{1}, \ldots, x_{n})$ for suitable $T^{\mu}_{n/l}$; at second order the condition generates the four-gluon term and fixes the normalisation of the local tree term of $T_{2}$. The theory is normalisable in this construction (the singular order of every distribution with $b$ external gauge, $g_{u}$ ghost and $g_{\tilde u}$ antighost operators, $d$ derivatives on them and $f$ fermion pairs is at most $4 - b - g_{u} - g_{\tilde u} - d - 3f$), with no regulator.
\item[(iii)] \emph{(Physical unitarity.)} Let $F_{\perp}$ be the states $\alpha$ with $Q\alpha = 0$ and no unphysical quanta, $P_{\perp}$ the projection onto it, $S_{\perp}(g) = P_{\perp}S(g)P_{\perp}$, and $\tilde T_{n}^{P_{\perp}}$ the $n$-point distributions of $S_{\perp}(g)^{-1}$, the sums over partitions of products $P_{\perp}T_{n_{1}}P_{\perp}\cdots P_{\perp}T_{n_{r}}P_{\perp}$ with sign $(-1)^{r}$. For every $n$, $\tilde T_{n}^{P_{\perp}} = P_{\perp}T_{n}^{+}P_{\perp}$ up to divergence terms, so $S_{\perp}(g)^{-1} = S_{\perp}(g)^{+}$ up to divergence terms, as formal series; the divergence terms vanish formally as $g \to 1$, which is not taken.
\end{enumerate}
\emph{Not in scope:} chiral couplings of the fermions, whose gauge anomaly is the one-loop obstruction, scalar matter and the 't Hooft gauge, gravitational backgrounds, the adiabatic limit, and anything beyond formal series.

## technical
Hurth's construction of non-abelian gauge theory in the causal approach of Epstein and Glaser uses only the free asymptotic fields. Gauge invariance is the condition that the commutator of the free BRST charge with each time-ordered product be a sum of divergences; it is proved to all orders, together with normalisability. It implies physical unitarity: on the subspace of states annihilated by the free charge and containing no unphysical quanta, the scattering operator is unitary up to divergence terms, which drop out formally when the interaction is switched on everywhere. The statement is about formal power series with a switching function; the limit of a constant switching function is not taken. Fermions are included; scalar matter is not.

## lay
In the 1990s the strong-force type of theory was built step by step, order by order in the coupling, using only free particles and their exact rules of combination, without the infinities that usually need to be cancelled by hand. The construction shows that the bookkeeping of fictitious particles (ghosts) stays consistent at every order and that probabilities of physical processes add up to one, in the formal sense and before the interaction is switched on everywhere. The series imports this result.

## one-liner
Hurth (1995): in causal perturbation theory of Yang-Mills with ghosts and Dirac fermions (Feynman gauge), the time-ordered products can be normalised so that the free BRST charge commutes with each up to divergences, to all orders, and the scattering operator restricted to the physical subspace is unitary up to divergence terms, as formal series with the adiabatic limit not taken.
