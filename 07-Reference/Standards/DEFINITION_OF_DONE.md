# DEFINITION_OF_DONE.md — Completion Checklists

**Authoritative for:** what "done" means at the task, phase and release level.
Requirements: `DX-006`, `DX-007`.
Templates: `TASK_TEMPLATE.md`, `REVIEW_TEMPLATES.md`. Standards:
`ENGINEERING_STANDARDS.md`.

**The rule behind all of it:** "done" means *verified*, not *written*. Reporting a task complete
without running its checks is the most damaging habit available in this workflow, because every
later session builds on the claim.

---

## 1. Task-level definition of done

A task's status becomes `done` only when **all** of these hold:

**Scope**
- [ ] Everything in the task's **Scope** is implemented.
- [ ] Nothing from **Out of scope** was touched.
- [ ] No unrelated refactoring, renaming or formatting churn is in the diff.

**Correctness**
- [ ] **Every acceptance criterion has been verified by running the stated command or check**, and
      the result is recorded in the session report.
- [ ] Any criterion that could not be verified is called out explicitly, with the reason — and the
      task is then `in-progress`, not `done`.

**Code quality** (`ENGINEERING_STANDARDS.md`)
- [ ] `npm run verify` green — typecheck, lint, format, tests, build, docs, E2E and audit, in one
      command. Run it **once, at the end**; while iterating use the narrowest check that can fail
      (`TOKEN_EFFICIENCY.md` §8). The two lines below are what it checks first and are kept for
      the case where it fails early and you are fixing one of them.
- [ ] `npm run typecheck` clean.
- [ ] `npm run lint` clean (including the import-boundary rule).
- [ ] No `any`, no type-silencing `as`, no non-null `!`.
- [ ] Errors typed and handled; no content in messages or logs.
- [ ] SQL parameterised and in a repository.
- [ ] Clock, ids and randomness injected.
- [ ] Naming matches `../GLOSSARY.md`.
- [ ] No `console.log`, no commented-out code, no TODO without a task id.

**Architecture**
- [ ] Module boundaries and dependency directions respected.
- [ ] Writes only to tables the module owns.
- [ ] Canon invariants upheld if knowledge was touched (evidence, protection, audit, realm,
      no auto-merge).
- [ ] Security rules upheld if IPC, filesystem, provider or model output was touched.

**Tests**
- [ ] New tests cover the task's behaviour and assert invariants, not implementation.
- [ ] `npm test` passes, **with no model installed**.
- [ ] Tests are deterministic (no sleeps, no network, no wall-clock dependence).
- [ ] A bug fix has a regression test that failed before the fix.

**Dependencies**
- [ ] No dependency added, or an ADR exists (`DX-013`).

**Documentation**
- [ ] Subsystem documentation updated where behaviour changed — in the same task, not later.
- [ ] `../technical/DATABASE_SCHEMA.md` updated in the same task as any schema change.
- [ ] `../technical/IPC_CONTRACTS.md` §4 updated for any new channel.
- [ ] `../product/FEATURE_MATRIX.md` statuses updated for the requirements implemented.
- [ ] An ADR written if a decision was made.
- [ ] **`../STATE.md` updated** with what was done, verification status, and the exact next task.

**Report**
- [ ] A short, honest summary: what was done, what was verified and how, anything notable, the next
      task. Not a recap of the diff.

## 2. What does *not* make a task done

- Code compiles. (That is `typecheck`, one line of the checklist.)
- Tests were written. (They must *pass*, and they must test the right thing.)
- "It works on my machine" with no command recorded.
- The feature works but the acceptance criteria were never read.
- Documentation "to be updated later".
- `STATE.md` left describing the previous task.
- The easy 80% done and the hard part quietly dropped. If part of the scope is genuinely blocked,
  finish everything else **in full** and say explicitly what was left out and why — scaling the
  work down is the user's decision, not the session's.

## 3. Phase-level definition of done

A phase is complete when the full phase completion review passes
(`REVIEW_TEMPLATES.md` §3). In summary:

- [ ] Every task `done`, or `deferred` with a recorded destination.
- [ ] Every phase exit criterion met, with evidence.
- [ ] Every acceptance workflow for the phase walked or automated
      (`../product/USER_WORKFLOWS.md` §Workflow → phase coverage).
- [ ] Every requirement the phase owns is `done` or explicitly deferred with a new home —
      **nothing silently dropped**.
- [ ] Full quality gates: typecheck, lint, unit/integration, E2E, recovery, benchmarks,
      evaluation suites (Phase 4+), `npm audit`.
- [ ] Hard evaluation gates met where they apply: zero false merges, 100% evidence fidelity,
      zero fabrication above threshold (`../technical/AI_EVALUATION.md` §3).
- [ ] `docs:check` passes: all requirement ids resolve, all cross-references resolve, every file
      under `docs/` is indexed.
- [ ] `/CLAUDE.md` still under 100 lines (`DX-004`).
- [ ] Provisional ADRs from this phase re-evaluated and marked accepted or superseded.
- [ ] `RISKS.md` re-scored; new risks added.
- [ ] `BACKLOG.md` updated with everything deferred.
- [ ] The short-prompt resumability test passes (`DX-001`).
- [ ] `STATE.md` points at the next phase's first task.

## 4. Release-level definition of done (Phase 8 onward)

- [ ] Full security review against `../technical/SECURITY.md` as a checklist, including the test
      inventory in §12.
- [ ] All performance budgets met on the reference machine (`../technical/PERFORMANCE.md` §2).
- [ ] Accessibility audit complete (`UX-016`).
- [ ] Backup, restore, corruption and portability paths manually exercised, not only tested.
- [ ] Cross-platform smoke test (macOS, Linux) with results recorded, including known gaps.
- [ ] Packaged application installs and runs on a clean machine; native modules load; first-run
      flow works.
- [ ] Migration from every prior released schema version verified on real-sized data.
- [ ] A universe created in an earlier version opens, with derived data rebuilt as needed.
- [ ] Licence and product name decided (`DX-011`, `DX-012`).
- [ ] User-facing documentation: what the app does, what the epistemic statuses mean, how review
      works, where data lives, and the honest limitations of local models.

## 5. Verification evidence

When reporting verification, name the command and the outcome:

> Acceptance criteria 1–4 verified: `npm test -- blockId` (1,000 property cases pass),
> `npm test -- save-transaction` (fault injection leaves no partial state). Criterion 5
> (undo restores ids) verified manually in the dev build — no automated coverage yet, tracked as
> `P1-T06b`.

That last sentence is the pattern to imitate: partial verification stated plainly, with the gap
given an owner.
