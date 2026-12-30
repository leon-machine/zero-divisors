---
id: synthesis.outcome-selector-on-two-spacelike-records-order-dependence-and-the-datum-it-needs
kind: claim
version: 1
title: 'The outcome selector on two spacelike records: order dependence and the datum it needs'
status: proved
region: synthesis
subject: tower
tags: [measurement-and-records, entanglement, indifference, finite-models]
proposed_by:
  kind: ai
  session: 2026-12-30-decidable
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: direction
- name: Claude Fable 5.2
  role: proposal, proof and drafting
  source: run 2026-12-30-decidable
review: draft
about:
- obj.synthesis.gtg-flat-spacetime-gauge-fields
derivations:
- name: main
  uses:
  - synthesis.chsh-over-the-rationals-pure-states-on-a-circle-and-the-pell-records@2
  - synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not@1
  - synthesis.local-records-give-the-chsh-bound-without-positivity-and-reversal-on-one-party-keeps-them@1
  - synthesis.indifference-is-curie-plus-single-valuedness@1
  - one-relation.schr-odinger-slow-shadow@8
  proof: proof-main.tex
checked_by:
- kind: proof
  derivation: main
- kind: check
  ref: check.py::check_weights_of_the_two_records_in_the_stored_state
- kind: check
  ref: check.py::check_sequential_rule_gives_the_weights_in_both_orders
- kind: check
  ref: check.py::check_declared_pair_depends_on_the_order
- kind: check
  ref: check.py::check_local_rules_and_dependence_on_the_distant_setting
- kind: check
  ref: check.py::check_no_order_from_the_lorentz_group_or_from_each_events_frame
- kind: check
  ref: check.py::check_exchange_of_the_parties_and_rules_covariant_under_it
- kind: check
  ref: check.py::check_a_record_of_an_events_own_reading_makes_its_weight_depend_on_the_distant_setting
lineage:
  motivated_by:
  - one-relation.record-chain-votes-measurement-without-collapse
extraction:
  open_problem: op.outcome-selector-premises
  note: >-
    Filed against op.outcome-selector-premises, attack item 5 (premise (C)) and the part of item 4 that
    concerns the rule (premise (B)), as the adversarial test: the stored selector is defined for one event, and
    this result applies it to two records at spacelike separation on a stored entangled state. Kill conditions
    registered before computing. Not fired: the order dependence has weight zero (it is at least 1/10 at every
    stored pair of settings); the rule changes the weight of a local record with the order or with the distant
    setting (it does not, at the level of weights). Fired: an order-free rule exists (clause (v): with a
    reading per event a rule covariant under the exchange of the parties needs no order, so what is needed is
    an order or an assignment of distinct rungs to the events, and the statement was weakened accordingly);
    and, in part, a stored structure supplies a common time (Premise (P-ii) of the entangling-phase prediction
    takes one from the configuration, at static Newtonian order, as a premise; nothing stored supplies one for
    all events). A prediction written before computing, weight |E|(2 - |E|)/2 for own rungs, was confirmed; the
    shared-sequence value (1 - E)/2 was not predicted. Prior art, all cited from memory and none imported:
    clause (iii) is Bell's theorem in the CHSH form with the bound on the local part of Elitzur, Popescu and
    Rohrlich (1992); that a deterministic completion with the quantum weights needs a preferred order of
    spacelike events is the known situation of pilot-wave theories (Bell; Duerr, Goldstein, Muench-Berndl and
    Zanghi, 1999); ordering each event by its own frame is the multisimultaneity proposal of Suarez and
    Scarani (1997), tested by Stefanov, Zbinden, Gisin and Suarez (2002); that knowledge of the hidden datum
    gives signals is Valentini's (1991). Nothing here is new physics: the content is the exact numbers for
    the stored state and rule, and the list of what the rule needs. Transport-absent: no clause uses the
    completion; the tower enters only as the source of the rungs. The survey in the Reading of stored
    structures that could order spacelike events is a search of stored statements, not a proof that none
    exists. The verdicts on premises (B) and (C) in the Reading are argued; whether to register any of the
    data named there as a premise is the maintainer's decision.
---

## formal
Notation of Theorem \claimref{synthesis.chsh-over-the-rationals-pure-states-on-a-circle-and-the-pell-records}: the algebra $\Cl_{\Q}(2,2)$ of two modes with generators $e_{j}$, $f_{j}$, $Q(e_{j}) = 1$, $Q(f_{j}) = -1$, parities $p_{j} = f_{j}e_{j}$, the adjoint $\dagger$, the settings $A_{1} = e_{1}$, $A_{2} = p_{1}$, $B_{1} = e_{2}p_{1}$, $B_{2} = p_{2}$, and $\omega$ the pure state $\omega_{\rho_{u}}$ of its clause (iii) at $u = -\tfrac12$, on which the CHSH element has the value $\tfrac{14}{5}$. \emph{Hypothesis (P)}: weights are the values of a state on projectors, as in that theorem (positivity of values, assumed there and here, not derived). Party $A$ records one of $A_{1}, A_{2}$ and party $B$ one of $B_{1}, B_{2}$; the projectors of the records are $F^{i}_{a} = \tfrac12(1 + aA_{i})$ and $G^{j}_{b} = \tfrac12(1 + bB_{j})$, $a, b = \pm 1$, and $E_{ij} = \omega(A_{i}B_{j})$. The two records are taken at spacelike separation: in clauses (i) to (iii), (v) and (vi) this enters only through the fact that the elements of the two parties commute, and in clause (iv) through the positions.

\emph{Readings and rules.} The selector of Theorem \claimref{synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not}, clauses (v) and (vi), is defined for one event: it reads fresh rungs $d_{1}, d_{2}, \dots$ of a string $s$ as the number $\sum_{k}2^{-k}s_{d_{k}}$ and declares the first outcome when that number is below the weight of the first outcome. For two events a \emph{reading} is a pair $(x, y) \in [0,1)^{2}$, the numbers of two disjoint sequences of rungs. The uniform weight on strings is the uniform weight on the unit square, and with $n$ rungs in each sequence the equal weight on the $4^{n}$ pairs $(k/2^{n}, l/2^{n})$; the \emph{weight} of a set of readings is its weight in this sense. A \emph{rule} assigns to every reading and every pair of settings $(i, j)$ a declared pair of outcomes $(a, b)$. The \emph{sequential rule} for an order of the two events declares the first event by the selector with the weight of its first outcome, and the second event by the selector with the conditional weight under (P) of its first outcome given the declared record of the first event. Two assignments of rungs to events are treated. \emph{Own rungs}: $A$ reads $x$ and $B$ reads $y$, in either order. \emph{Shared sequence}: the event that is first reads $x$ and the other reads $y$.
\begin{enumerate}
\item[(i)] \emph{(The weights of the two records; computed.)} $\omega(A_{i}) = \omega(B_{j}) = 0$ and $(E_{11}, E_{12}, E_{21}, E_{22}) = (\tfrac35, \tfrac45, \tfrac45, -\tfrac35)$. Every $F^{i}_{a}$ commutes with every $G^{j}_{b}$; for fixed $(i, j)$ the four products $F^{i}_{a}G^{j}_{b}$ are projectors with sum $1$, and
\[
\omega(F^{i}_{a}G^{j}_{b}) = \omega(F^{i}_{a}G^{j}_{b}F^{i}_{a}) = \omega(G^{j}_{b}F^{i}_{a}G^{j}_{b}) = \tfrac14(1 + ab\,E_{ij}) .
\]
The weight of the pair of records is the same for both orders of conditioning; each record has weight $\tfrac12$, and the conditional weight of one record given the other is $\tfrac12(1 + ab\,E_{ij})$, one of $\tfrac{1}{10}, \tfrac15, \tfrac45, \tfrac{9}{10}$.
\item[(ii)] \emph{(The sequential rule: the same weights in both orders, different declared pairs; proved, the numbers computed.)} (a) For each pair of settings, each order and each assignment, the set of readings on which the sequential rule declares $(a, b)$ has weight exactly $\tfrac14(1 + ab\,E_{ij})$. So every weight of records under the rule is that of (P), is the same in both orders, and the weight of one party's record does not depend on the order or on the other party's setting. (b) For a pair of settings with correlator $E$, the set of readings on which the pairs declared in the two orders differ has weight
\[
w_{\mathrm{own}}(E) = \tfrac12|E|(2 - |E|), \qquad w_{\mathrm{shared}}(E) = \tfrac12(1 - E) ,
\]
that is $\tfrac{21}{50}, \tfrac{12}{25}, \tfrac{12}{25}, \tfrac{21}{50}$ on own rungs and $\tfrac15, \tfrac{1}{10}, \tfrac{1}{10}, \tfrac45$ on a shared sequence, at the settings $(1,1), (1,2), (2,1), (2,2)$. On a shared sequence the pair declared in one order is the pair declared in the other with its entries exchanged. (c) With $n \ge 1$ rungs in each sequence and $N = 2^{n}$, $c = \lceil N(1 - |E|)/2\rceil$, for $N(1 - |E|)/2$ not an integer, the number of the $N^{2}$ readings on which the two declared pairs differ is, on own rungs, $\tfrac12N^{2} - 2c(c - 1)$ for $E > 0$ and $\tfrac12N^{2} - c^{2} - (c - 1)^{2}$ for $E < 0$, and on a shared sequence $\tfrac12N(2c - 1)$ for $E > 0$ and $\tfrac12N(2N - 2c + 1)$ for $E < 0$. For $n = 1, \dots, 5$: at $E = \tfrac35$ the counts are $2, 8, 28, 104, 428$ (own) and $1, 2, 12, 56, 208$ (shared); at $E = -\tfrac35$ they are $1, 7, 27, 103, 427$ and $3, 14, 52, 200, 816$.
\item[(iii)] \emph{(Rules local at a reading; proved. The inequality is prior art, restated.)} Let $\Lambda$ be a set with a probability weight $\mu$ that does not depend on the settings, and let a rule give outcomes $a_{ij}(\lambda), b_{ij}(\lambda) = \pm 1$. Let $L$ be the set of $\lambda$ at which $a_{i1} = a_{i2}$ and $b_{1j} = b_{2j}$ for all $i, j$ (no outcome depends on the other party's setting). On $L$, $a_{11}b_{11} + a_{12}b_{12} + a_{21}b_{21} - a_{22}b_{22} = \pm 2$. Hence the sum $S$ of the four correlators of the rule, the last with a minus sign, satisfies $S \le 2\mu(L) + 4(1 - \mu(L))$, and a rule with the correlators of (i), $S = \tfrac{14}{5}$, has
\[
\mu(\Lambda \setminus L) \ \ge\ \tfrac12(S - 2) = \tfrac25 .
\]
For the sequential rule in the order $A$ then $B$ on own rungs the weight is $\tfrac{7}{10}$, and the value of the combination at a reading is $4$, $2$, $-2$ with weights $\tfrac35$, $\tfrac{3}{10}$, $\tfrac{1}{10}$. The selector applied at each event with the weight $\tfrac12$ of that event's own record in $\omega$, with no reference to the other record, gives $S = 0$ on own rungs and $S = 2$ if both events read the same rungs: not the weights of (i).
\item[(iv)] \emph{(No order from the restricted Lorentz group, and none from each event's own frame; proved.)} In $\Cl_{\Q}(1,3)$ with generators $\gamma_{0}, \dots, \gamma_{3}$, $Q(\gamma_{0}) = 1$, $Q(\gamma_{k}) = -1$, let $v = \sum_{\mu}v^{\mu}\gamma_{\mu}$ be spacelike, $Q(v) < 0$. For spatial indices $k \ne l$ with $(v^{k}, v^{l}) \ne (0, 0)$ put $w = v^{l}\gamma_{k} - v^{k}\gamma_{l}$ and $B = vw$. Then $v \cdot w = 0$, $Q(w) < 0$, $B$ is a bivector with $B^{2} = -Q(v)Q(w) < 0$, and $BvB^{-1} = -v$. For $t \ge 0$ the element $1 + tB$ is invertible, $(1 + tB)(1 - tB) = 1 - t^{2}B^{2} > 0$, and $x \mapsto (1 + tB)\,x\,(1 + tB)^{-1}$ is a path of isometries from the identity at $t = 0$ to $x \mapsto BxB^{-1}$ as $t \to \infty$. So every spacelike vector is carried to its negative by an element of the restricted Lorentz group, and no function $s$ on the spacelike vectors with values $\pm 1$ and $s(-v) = -s(v)$ is invariant under that group. A unit timelike $u$ orders two events with $x_{B} - x_{A} = v$ by the sign of $u \cdot v$ when $u \cdot v \ne 0$. For $v = \gamma_{1}$, the vectors $u_{A} = \tfrac14(5\gamma_{0} - 3\gamma_{1})$ and $u_{B} = \tfrac14(5\gamma_{0} + 3\gamma_{1})$ have $Q(u_{A}) = Q(u_{B}) = 1$, $u_{A} \cdot v = \tfrac34$ and $u_{B} \cdot v = -\tfrac34$: each event is first in the frame of its own vector, and with the two vectors exchanged each is second. If each event applies the selector as the first one, the rule is that of the last sentence of (iii), $S = 0$ or $S = 2$. If each applies it as the second one, on own rungs, the two conditions ``$a = +1$ exactly when $x < \tfrac12(1 + bE)$'' and ``$b = +1$ exactly when $y < \tfrac12(1 + aE)$'' have exactly one solution on a set of readings of weight $1 - E^{2}$ and two on a set of weight $E^{2}$ ($\tfrac{9}{25}$ and $\tfrac{16}{25}$ at the stored settings): there no pair is declared.
\item[(v)] \emph{(Exchange of the parties: an order, or distinct rungs; proved.)} The element $\Sigma = \tfrac12\bigl(1 + A_{1}B_{1} - (A_{1}A_{2})(B_{1}B_{2}) + A_{2}B_{2}\bigr)$ is self-adjoint with $\Sigma^{2} = 1$, $\Sigma A_{i}\Sigma = B_{i}$, and $\Sigma\rho_{u}\Sigma = \rho_{u}$ for every rational $u$: the exchange of the parties is a symmetry of the state, and of the state with the pair of settings $(i, i)$. Call a rule \emph{covariant under the exchange} if exchanging the parties' settings and their readings exchanges the declared outcomes. With one shared reading $z$, a covariant rule declares $a = b$ at the settings $(i, i)$ for every $z$, while by (i) the outcomes are unequal with weight $\tfrac12(1 - E_{ii})$, that is $\tfrac15$ and $\tfrac45$; in the state $\rho_{0}$ at the settings $(2, 2)$ the weight is $1$. So no rule on one shared reading is covariant and has the weights of (P): the shared sequence needs an order of the two events. With a reading per event there is a covariant rule with the weights of (i) and no order: with $t = x + y \bmod 1$ and $E = E_{ii}$, declare $(+,+)$ if $t < \tfrac14(1 + E)$, $(-,-)$ if $\tfrac14(1 + E) \le t < \tfrac12(1 + E)$, and otherwise $(+,-)$ if $x < y$ and $(-,+)$ if $x > y$ (the readings with $x = y$ have weight zero). In it the comparison of the two readings takes the place of the order, and each outcome depends on both readings.
\item[(vi)] \emph{(A record of an event's own reading; computed.)} In the sequential rule on own rungs with the order $A$ then $B$, the weight of the outcome $b = +1$ over the readings $x$, given $y$, depends on the setting $i$ of the other party exactly for $y \in [\tfrac{1}{10}, \tfrac15) \cup [\tfrac45, \tfrac{9}{10})$, a set of weight $\tfrac15$: for $j = 1$ it is $(1, \tfrac12)$ on the first interval and $(0, \tfrac12)$ on the second, at $i = (1, 2)$; for $j = 2$ it is $(\tfrac12, 1)$ and $(\tfrac12, 0)$. Averaged over $y$ it is $\tfrac12$ for both settings, by (ii)(a).
\end{enumerate}
\emph{Reading (argued, not proved).} (a) \emph{The rule.} For two records on an entangled state the selector of one event must be extended, and by (iii) it cannot be extended event by event with each event's own weight: the state that enters at one event has to be conditioned on the other event's record, or the pair has to be declared jointly. In the wording of the open problem, premise (B) in the form ``the outcome is declared by the sign of a value in which the system's own state enters'' fails for the stored state if the system's own state is its state without the other record ($S \le 2 < \tfrac{14}{5}$), and stands only in the form in which the other record enters. Any rule of this kind depends on the distant setting on a set of strings of weight at least $\tfrac25$. This is Bell's theorem, restated on the tower with the stored numbers; it is prior art. (b) \emph{The order.} By (ii) the declared outcomes depend on the order of the two events on a set of strings of weight between $\tfrac{1}{10}$ and $\tfrac45$, while every weight is the same in both orders. So no stored result that is a function of weights fixes the order, two selectors that differ only in the order agree with every stored weight, and on this state the order is a datum of the selector that the stored results neither supply nor exclude. (c) \emph{What could supply it.} Not the restricted Lorentz group, and not the frame of each event, by (iv); the split that Premise (P) uses is the laboratory's own. Step (3) of Theorem \claimref{one-relation.schr-odinger-slow-shadow} says that the frozen point is de Sitter invariant and singles out no time direction, that a theorem selecting one would break that invariance, and that the frame is state data or observer data, never law data. On flat spacetime with the gauge fields of Definition \claimref{obj.synthesis.gtg-flat-spacetime-gauge-fields}, a displacement moves the fields over the background (its clause (e)), so the position of an event on the background orders nothing in a gauge-invariant way, and the order of the derived metric is the causal one, which leaves spacelike pairs unordered. The wall sequence of Corollary \claimref{tower.answers-iteration-question} indexes the rungs, which it places away from the physical region, and not the events. The slice of the descent is left free in the store (decision of 16 November 2026, recorded with Proposition \claimref{synthesis.descent-slice-constraints-and-the-three-readings-of-a-white-deposit}). One stored premise takes a common time from the configuration: clause (P-ii) of Premise \claimref{synthesis.premise-element-reading-and-premises-of-the-entangling-phase}, at static Newtonian order, for one prediction. This is a survey of stored statements and not a proof that the store holds no order. On it: as law data an order of spacelike events contradicts the stored step (3); as observer data it fails by (iv); as state data it is a datum the store does not hold, a time function on events, or by (v) an assignment of distinct rungs to the events with a joint rule. (d) \emph{Indifference.} The stored wording of the indifference premise (Premise \claimref{scrambling.indifference-structural-premise-series}) names assignments and orderings among the distinctions a construction may not carry unless the framework determines them, and by Theorem \claimref{synthesis.indifference-is-curie-plus-single-valuedness}(1) a covariant single-valued construction singles out no ordering that the stabiliser of the data does not fix; clause (v) is that statement for the exchange of the parties. On that wording premise (C), an order of reading, is excluded for spacelike events unless a stored structure determines the order, and (c) finds none; this is a statement about the wording of a postulate and about a survey, not a refutation by theorem. (e) \emph{The requirement that no signal pass outside the light cone} is met by the sequential rule at the level of weights, (ii)(a). By (vi) it is met only if no record of a rung exists before the event that reads it: with such a record the weight of an outcome depends on the distant setting. The clause of the selector's premise (A) that rungs are fresh for each event is therefore needed for the requirement, and it has to be read as excluding every earlier record of those rungs, while the same premise takes the occupation context, in which the rung values lie, as the level of facts. Transport-absent.

## technical
The stored selector of outcomes reads fresh rungs of the tower as the binary digits of a number and declares the first outcome when the number is below that outcome's weight. It is defined for one event. This result applies it to two records at spacelike separation on a stored entangled state of two modes (CHSH value $\tfrac{14}{5}$ under Hypothesis (P), correlators $\tfrac35, \tfrac45, \tfrac45, -\tfrac35$ at the stored settings).

Applied event by event with each event's own weight, the rule gives $S = 0$ or $2$, not the stored weights; this is Bell's theorem. Applied in an order, with the second threshold the conditional weight given the first record, it gives the weights of (P) exactly in either order and with either assignment of rungs, so no weight depends on the order or on the distant setting. The declared outcomes do depend on the order: on a set of strings of weight $\tfrac12|E|(2 - |E|)$ if each event has its own rungs ($\tfrac{21}{50}$ and $\tfrac{12}{25}$ here) and $\tfrac12(1 - E)$ if the first event takes the first rungs of one sequence ($\tfrac15$, $\tfrac1{10}$, $\tfrac45$). Any deterministic rule with these weights depends on the distant setting on weight at least $\tfrac25$.

No order of spacelike events is invariant under the restricted Lorentz group (every spacelike vector is reversed by a rotation, written out as $B = vw$), and ordering each event by its own frame fails: two frames order one pair oppositely, and then the rule gives $S = 0$ or $2$, or declares nothing on weight $E^{2}$. The exchange of the parties is a symmetry of the state; with one shared sequence a rule covariant under it declares equal outcomes, against weights $\tfrac15$, $\tfrac45$ and $1$ of unequal ones, so a shared sequence needs an order. With rungs assigned to each event a covariant rule exists in which the comparison of the two numbers replaces the order. So the selector needs, for spacelike records, an order of events or an assignment of distinct rungs to events. Given a record of its own rungs, an event's outcome has a weight that depends on the distant setting ($0$ against $\tfrac12$), so the rule respects the requirement of no signal outside the light cone only if rungs cannot be recorded before they are read. The Reading surveys the stored structures that could supply an order and finds none for all events.

## lay
The series holds a recipe that would pick the result of a measurement: read some fresh switches of the framework's endless ladder as a number between 0 and 1, and say the first result happens if that number is below the usual odds. The recipe was written for one measurement. Here it is tried on two measurements made far apart, at the same time as far as any light signal is concerned, on a pair of systems that are entangled.

Three things come out, all as exact numbers. First, each measurement cannot use the recipe on its own: the results would then be too weakly linked, which is the old theorem of Bell. One measurement has to take the other's result into account. Second, if they are done in an order, the odds of every result come out right whichever goes first, and nobody can use this to send a message. But the actual results the recipe names are different in the two orders for a large share of switch patterns, between a tenth and four fifths depending on the case. Third, nothing in special relativity says which of two such events is first, and letting each measurement count itself first breaks the recipe. So the recipe needs something extra: either an agreed order of far-apart events, or a fixed allotment of switches to each event, in which case the two numbers themselves can settle who gets which result. The series stores neither. One more point: if anyone could look at an event's switches before the event used them, the result there would visibly depend on a choice made far away, which the series forbids; so the switches must be unreadable until used.

## one-liner
Under (P), on the stored two-mode state of CHSH value $\tfrac{14}{5}$: the selector applied to two spacelike records in an order gives the stored weights in either order, but the declared pair depends on the order on strings of weight $\tfrac{21}{50}$, $\tfrac{12}{25}$ (own rungs) or $\tfrac15$, $\tfrac{1}{10}$, $\tfrac45$ (shared sequence); applied event by event it gives $S \le 2$; no Lorentz-invariant or per-frame order exists, an exchange-covariant rule needs distinct rungs per event, and a record of an event's own rungs would make its outcome's weight depend on the distant setting.
