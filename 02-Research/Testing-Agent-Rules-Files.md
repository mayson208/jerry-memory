# Testing whether a CLAUDE.md or AGENTS.md file helps

**Topic:** Agent skills & Claude Code
**Researched:** 2026-12-29
**Why:** Mason picked a fair tester for rules files as a possible portfolio project
**Related:** [[Next-Project-Options]] · [[PC-Game-Tweaks-What-Works-and-How-to-Test]] · [[Agent-Skills-Shortlist]]
**Asked as:** does CLAUDE.md help · does AGENTS.md help · test a rules file · clean Claude run without my settings · how many agent runs · A/B test agent instructions

## Answer first
Studies find little or no change in tasks solved from CLAUDE.md or AGENTS.md files, and disagree on cost. Rules help most when they say something the code does not show. At least six free tools already test a file with and without; agent-ab was the most careful one read. Small tests miss most effects: 10 tasks x 5 runs per side finds only a change of about 28 points in tasks passed, or 18% in cost.

## What the studies found
- [ETH Zurich, v3](https://arxiv.org/html/2602.11988): 438 tasks, 4 agents. No significant change in tasks solved. AI-written files cost 20 to 23% more. Older versions gave other numbers, and some tools still quote those.
- [Lulla et al.](https://arxiv.org/html/2601.20404): 124 pull requests with Codex. Median time 29% lower and output tokens 17% lower. Correctness was not tested.
- [McMillan](https://arxiv.org/pdf/2605.10039): 1,650 Claude Code sessions. File size, rule position and splitting made no detectable difference (abstract, plus a search of the text).
- [Arabat and Sayagh](https://arxiv.org/html/2606.13449): merge rate rose by 20% or more in 28% of projects and fell in 26% (read in part).

## Tools that exist
[agent-ab](https://github.com/h-a-forster/agent-ab), [ablate](https://pypi.org/project/ablate-cli/), [contexttest](https://github.com/erickdronski/contexttest), [prove-it](https://github.com/kim40404/prove-it), [cc-bench](https://github.com/Galou3/cc-bench) and [Gauntlet](https://github.com/blaine-hiers/Gauntlet). All are new, with almost no stars. `claude plugin eval` is official, but [leaves CLAUDE.md out](https://code.claude.com/docs/en/plugin-evals).

Free pilot on Mason's PC: the verdict code of four tools on 1,200 made-up experiments per cell, with an assumed task difficulty.
- Main verdicts called two identical setups different in 0 to 8% of cases.
- contexttest named a "leader" between identical setups 48 to 69% of the time, marked as weak evidence.
- A true gain of 20 points was found 13 to 53% of the time with 10 tasks.

## Traps

| Looks like | Cause and fix |
|---|---|
| The rule changes nothing at all | The agent never read the file. Claude reads AGENTS.md only when no CLAUDE.md is in or above the folder. Plant a marker word and check |
| The "without" side still follows your rules | Your personal CLAUDE.md leaked in, for example because the work folder sits inside the user folder |
| `--bare` needs a key | It ignores the plan login, and skips the project's CLAUDE.md too. `--safe-mode` also turns off every CLAUDE.md |

- **Clean run, from the docs, not tried:** empty `CLAUDE_CONFIG_DIR`, work folder outside the user folder, `--setting-sources project`, `--strict-mcp-config`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`. Before 2.1.347 files in `~/.claude` could still load. For Codex: empty `CODEX_HOME`.
- **Cost:** agent-ab's published runs averaged $0.044 each on Haiku 5.5 and $0.138 on Sonnet 5.5.
- **Billing:** `claude -p` signed in with a plan [uses the plan's limits](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan) (checked 2026-12-29).
- Claude's command sandbox [does not run on plain Windows](https://code.claude.com/docs/en/sandboxing).

## Sources
Linked above, read 2026-12-29. Pilot and run counts: measured on Mason's PC, scripts in the private `agent-rules-tester` repo under `docs/research/`.
