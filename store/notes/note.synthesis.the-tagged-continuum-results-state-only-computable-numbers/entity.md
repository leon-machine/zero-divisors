---
id: note.synthesis.the-tagged-continuum-results-state-only-computable-numbers
kind: note
version: 1
title: The results tagged as needing the continuum state only computable numbers
status: remark
subject: clifford-structure
proposed_by:
  kind: ai
  session: 2026-12-04-computable-continuum
ai_involved: 'yes'
credit:
- name: Leon Butler
  role: question and direction
- name: Claude Opus 5.5
  role: 'proposal, screen and drafting'
  source: run 2026-12-04-computable-continuum
- name: Claude Opus 5.5
  role: independent review
  source: run 2026-12-04-computable-continuum, cold referee
comments_on:
- synthesis.continuum-completion-premise
- synthesis.completion-recovers-the-real-clifford-algebras
- synthesis.de-sitter-static-boost-frozen-point
- synthesis.premise-window-reading-of-the-atom-ladders
- synthesis.geometric-modular-conjugations-on-a-generator-give-the-null-ground-state
extraction:
  note: >-
    Records the verdict, in its narrow form, of the run of 4 December 2026 on Leon's question whether the
    series needs more than the computable continuum. Pre-registered before any scan; read-only on the store;
    refereed cold ("stands with corrections, in its narrow form only", five major findings, all accepted).
    A note carries no check. No existing entity is changed. Ledger: transport-absent.
---

## formal
\emph{Question.} Premise (F4) (\claimref{synthesis.continuum-completion-premise}) completes the coefficients to a complete ordered field. Does any stored result need a number that no rule produces from the rationals?

\emph{Verdict, narrow form.} Among the 136 results tagged \texttt{needs-continuum} none was found that needs one: every specific number they state, and every object they assert to exist for the instances the series uses, is computable. No stored result was found to state a non-computable number or to need one for its physical content. This is narrower than the question in three ways. (1) Population: the tag marks scalars outside $\Q(I)$, so completions of an algebra or a state space with rational scalars are outside it (the CAR classification and its even-charge limit, the continuum I-state, KMS states through inductive limits, the rank completion of the switch tower, the BKL no-go). (2) Reading: quantifiers range over computable inputs while continuity, measure, Borel sets, spectral measures and operator topologies keep their classical meaning. In the replacement reading, with the computable reals as the ambient field, standard facts fail (no Heine--Borel, no intermediate value theorem for continuous functions, measure zero), and stored clauses of that kind exist (``almost every'' and Lebesgue points in \claimref{synthesis.geometric-modular-conjugations-on-a-generator-give-the-null-ground-state}, Borel windows in \claimref{synthesis.premise-window-reading-of-the-atom-ladders}). (3) What was shown is instance-level computability of the stated content, not that the proofs run over the computable reals.

\emph{The weaker-form class.} Eleven results were first found to keep their content only in a weaker stated form (a bracket for a zero, an inequality for an infimum, an ``if and only if'' for an undecidable label); a referee sample of 20 of the remaining 124 moved 7 more, among them the de Sitter static boost (\claimref{synthesis.de-sitter-static-boost-frozen-point}, a trichotomy on the sign of $\Lambda$) and \claimref{synthesis.completion-recovers-the-real-clifford-algebras}, whose completeness hypothesis is vacuous over the computable reals and which survives through the Euclidean property. On that sample's rate, roughly 20 to 70 of the 124 belong in the weaker-form class. Every one found keeps its content in a stated computable form. Case splits on a real equality (the sign of $\Lambda$, an irrational parameter, equality at zero weight) are the most common reason.

\emph{Follow-up.} The stronger question, whether these results can be proved constructively, is the subject of \claimref{note.synthesis.constructive-status-of-the-continuum-dependent-results}.

## technical
pending

## lay
pending

## one-liner
None of the 136 results tagged as needing the continuum was found to need a number that no rule produces from the rationals; this is the narrow, restriction-reading form of the claim.
