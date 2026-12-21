# TOKEN_EFFICIENCY.md — Context Discipline for Development Sessions

**Authoritative for:** the rules that keep AI development sessions cheap, focused and resumable.
Requirements: `DX-001`, `DX-005`, `DX-010`.
Session procedure: `SESSION_WORKFLOW.md`. Index of documents: `../INDEX.md`.

**Why this is a first-class project requirement:** this product is large enough that no single
session can hold it in context, and development will span many sessions with cleared histories.
The repository must therefore carry the context, and each session must read only the slice it
needs. Context spent re-deriving known facts is context not spent on the task — and a session that
runs out of room mid-task is how half-finished work and inconsistent architecture get committed.

---

## 1. The ten rules

1. **Never require conversation history.** Everything needed to resume is in `../STATE.md`, the
   phase document and the subsystem docs. If you find yourself needing something that was only said
   in chat, that is a documentation bug — fix it in the repository.
2. **Never read the whole repository.** `Grep`/`Glob` first, then read the specific file, then read
   the specific range.
3. **Never re-read the full specification.** `REQUIREMENTS.md` is grep-indexed by requirement ID.
   Read the rows you need.
4. **Search before reading.** A `Grep` for a symbol costs a fraction of reading the file that
   contains it, and tells you which file to read.
5. **Read ranges, not files**, for anything over ~400 lines. Read the function, not the module.
6. **Never print file contents into chat.** Edit the file. The user can read the file; the
   conversation does not need a copy.
7. **Keep summaries to a few lines.** "Implemented X in `a.ts`, `b.ts`; tests pass; acceptance
   criteria 1–3 verified" is a complete report. A bulleted recap of work the user can see in the
   diff is waste.
8. **Avoid subagents** unless the user asks. A subagent starts cold and re-derives context this
   session already has; it is the expensive path.
9. **Prefer deterministic scripts and tests** over reading output and reasoning about it. A test
   that asserts an invariant is cheaper and more reliable than inspecting data by eye.
10. **Record decisions** in an ADR so the next session does not re-litigate them.

## 2. Anti-patterns, with the cheaper alternative

| Anti-pattern | Cost | Instead |
| --- | --- | --- |
| Reading `docs/` top to bottom "for context" | tens of thousands of tokens | Read `STATE.md` + the task entry + the 1–3 docs the task names |
| `Read` on a 2,000-line file to change one function | thousands | `Grep` for the function, `Read` with `offset`/`limit` |
| Printing a file to explain a change | duplicates the file | Describe the change in one sentence; the diff is the detail |
| Listing a whole directory tree | noise | `Glob` the specific pattern |
| Inspecting `node_modules`, `dist`, databases, logs, lockfiles | enormous, useless | Never. If a dependency's behaviour is in question, read its types or its docs |
| Re-running a failing command unchanged | burns context, learns nothing | Read the error, form a hypothesis, change one thing |
| "Let me also refactor this while I'm here" | unbounded scope creep | Note it in `../BACKLOG.md`; stay in scope |
| Re-explaining the architecture each session | repeated cost forever | It is in `../ARCHITECTURE.md`; link to it |
| Asking the user something the docs answer | round trip plus rework | Grep the docs first |
| Reconsidering a settled decision | re-derives an ADR | Read `../decisions/`; only new evidence reopens a decision |
| Large speculative implementations | discarded work | Implement the assigned task only |
| Running the full E2E suite to check a unit change | minutes and output | Run the narrowest relevant suite |

## 3. Reading budget per task

A well-scoped task should need roughly:

| Source | Budget |
| --- | --- |
| `../STATE.md` | always, ~100 lines |
| The task entry in its phase doc | always, ~30 lines |
| Subsystem docs named by the task | 1–3 documents |
| Source files | 3–8 files, mostly in ranges |
| Test files | 1–3 |

If a task appears to need more than that, the task is too large — **split it** and record the split
in the phase document. Splitting a task is always cheaper than running out of context inside one.

## 4. When to start a fresh context

Start fresh when:
- a task is complete and `STATE.md` is updated (the normal case — one task per session is the
  intended rhythm);
- the current context is mostly exploration and failed attempts rather than the work;
- switching to a different subsystem, where none of the loaded context applies;
- a long debugging session has concluded and the fix is understood (write the finding down, then
  start fresh to implement it).

Do **not** start fresh mid-task with unsaved understanding. Write what you learned into
`STATE.md` or an ADR first — undocumented understanding is the thing most expensive to rebuild.

## 5. When to compact instead

Compact when the task is still in progress and genuinely large (a multi-file feature with
verification pending). Preserve, per `/CLAUDE.md`:

- the active task ID and its requirement IDs;
- files created and modified so far;
- unresolved errors with their **exact** messages;
- decisions made this session and whether an ADR was written;
- which acceptance criteria are verified and which are not;
- the exact next action.

Discard: exploratory file reads, directory listings, superseded attempts, tool output already acted
on, and any file content now reflected on disk.

## 6. Model and effort selection

Guidance, not policy — the user chooses:

| Work | Suited to |
| --- | --- |
| Schema design, canon/epistemic logic, pipeline correctness, security boundaries, architecture | the strongest model available; these decisions are expensive to get wrong |
| Routine implementation against a clear spec, mechanical refactors, fixture and corpus generation, doc-only edits | a faster model is usually sufficient |
| **Writing tests**, or any task whose acceptance is "a test proves X" | the strongest model available — see the note below |
| Grep-and-read investigation, file inventories | a faster model, or just do it directly |
| Prompt engineering for the app's own prompts | strongest model; subtle and evaluation-gated |

**Why test writing moved up.** It was listed with routine implementation until `P2-T02`, where
three separate suites were initially wrong **in ways that still passed**: 25 component tests
asserting against a panel that had never searched (a `setTimeout` the helper never advanced), an
end-to-end test that passed with the behaviour it existed to check disabled, and a criterion-6
suite a conditional trigger survived. A vacuous test is worse here than a slow task, because
`../STATE.md` then records the criterion as verified and the next session believes it. Budget the
model where a false green is expensive, not merely where the code is hard.

## 7. When a subagent is actually warranted

Only on the user's request, and then for: a broad read-only search across many files whose *answer*
is wanted rather than its file dumps; or an isolated investigation whose intermediate reading would
otherwise flood this context. Never for implementation work the current session can do, never for
"thoroughness", and never several in parallel — each one re-derives context and the results must
then be reconciled.

## 8. Tool output discipline

- Prefer `Grep` with `head_limit` over unbounded searches — **and size the limit to the question.**
  A truncated search is worse than an expensive one: `| head -5` once hid a `onContextMenu` the
  Phase 1 completion review then wrongly reported as absent, and a case-sensitive grep for `error`
  hid a `ConfigError` that meant a new lint rule was not running at all.
- Prefer `npm test -- <path>` over the whole suite while iterating, and the narrowest typecheck
  project over `npm run typecheck`.
- **Run the gate set once, as `npm run verify`.** Eight gates, one command, one round trip. Do not
  re-run `lint` or `format:check` after each edit; they are cheap to run and expensive to read.
- **Do not re-read a file you wrote this session to find an anchor to edit.** `Edit` errors on a
  mismatch, so a confirming read buys nothing.
- Pipe nothing enormous into the conversation; write it to the scratchpad and read what matters.
- Do not inspect generated artefacts, build output, database dumps or dependency directories.
- When a command produces hundreds of lines, read the failure, not the log.

## 9. Documentation discipline (`DX-005`)

One authoritative location per category of information; everywhere else cross-references it. This
is a token rule as much as a correctness rule: duplicated requirements mean a session reads two
copies and then has to decide which is current.

When writing documentation:
- state a thing once, in its authoritative document;
- cross-reference with a path and a section, not by restating;
- keep `../STATE.md` operational and short — history belongs in ADRs and phase documents;
- keep `/CLAUDE.md` under 100 lines (`DX-004`).

## 10. The short-prompt test (`DX-001`)

The repository passes if this works:

> "Read `docs/STATE.md` and implement the next approved task."

Checked at every phase boundary (`DEFINITION_OF_DONE.md` §Phase). If a session given only that
sentence cannot proceed correctly, `STATE.md` or the phase document is deficient, and fixing it is
the next task.
