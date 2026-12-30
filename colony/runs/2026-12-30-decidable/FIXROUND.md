# Fix round, run 2026-12-30-decidable

You are the author of the entities named in the orchestrator's message, resumed. Read the referee report named
there (colony/runs/2026-12-30-decidable/verify/<referee>.md), the sections of it on your entities only.

Rules.
- Apply every fix the referee asks for, in place, in store/claims/<your-id>/ (entity.md at every level, the
  proof, the check). An OVERSTATED verdict means the weaker statement at every level: title, one-liner, lay,
  technical, formal, and the proof's opening. Labels (proved / computed / argued) follow the referee unless you
  rebut with a computation, which you write into your fixes file.
- A clause that rests on float sampling, on literature from memory or on an unstored standard theorem is not
  "proved": say what it rests on in the statement.
- Tighten any check the referee could perturb without failure.
- Also apply the bridge notes addressed to your cluster in findings/bridges.md, where they ask for a citation
  or a sentence.
- Do not create new entities, do not edit any store file outside your own new folders, no git state changes, no
  spawning, no full-store check, no killing processes.
- Gates: run only `python3 colony/runcheck.py store/claims/<id>/check.py` and
  `python -m tp.lint <id> --store store`. The orchestrator reruns check4 and the mutation test centrally.
- Write colony/runs/2026-12-30-decidable/findings/fixes-<your-name>.md: per referee point, what you changed or
  your rebuttal; "check4: pending (orchestrator)"; and any change to your "Decisions for Leon".
Reply in at most 10 lines: fixes applied, rebuttals, anything you could not fix.
