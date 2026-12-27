<div align="center">

<img src="assets/jerry-brain.gif" alt="JERRY-MEMORY 3D Neural Brain" width="440" />

# JERRY-MEMORY

**Persistent AI Memory Vault & Personal Second Brain**

[![Obsidian Vault](https://img.shields.io/badge/Obsidian-Vault-7C3AED?style=for-the-badge&logo=obsidian&logoColor=white)](https://obsidian.md)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Auto--Synced-D97757?style=for-the-badge&logo=anthropic&logoColor=white)](https://claude.ai)
[![JERRY](https://img.shields.io/badge/Companion-JERRY-38BDF8?style=for-the-badge&logo=github&logoColor=white)](https://github.com/mayson208)

*Long-term cognitive memory for **JERRY** and Claude Code — structured as an Obsidian knowledge graph and automatically synced to GitHub.*

[Vault Home](00-HOME.md) · [Patch Notes](docs/PATCH-NOTES.md) · [Architecture](#architecture) · [Vault Map](#vault-map) · [Active Project](#active-project) · [Standards](#engineering-standards--templates) · [Automation](#automation)

</div>

---

## What It Does for Claude

<img src="assets/memory-update.png" alt="In tests: 92% of key facts right, was 78%. The right note comes up 2.2 times as often. 3 in 4 answers had every key fact, was about 1 in 2." />

Against no memory at all: **54%** of key facts right without it, **90%** with it. [Patch notes](docs/PATCH-NOTES.md) · [How it was tested](evals/proof)

---

## Architecture

**JERRY-MEMORY** bridges ephemeral AI coding sessions and persistent human knowledge. Context is restored on session start, captured via a `Stop` hook on exit, and browsed locally as an [Obsidian](https://obsidian.md) graph.

```mermaid
flowchart LR
    A[Claude Code Session] -->|Start: restore context| B[memory_loader.py]
    B --> C[(JERRY-MEMORY Vault)]
    A -->|End: Stop hook| D[memory_saver.py]
    D -->|Log session & timestamp| C
    C -->|Auto-commit & push| E[GitHub Repository]
    C <-->|Graph & wikilinks| F[Obsidian]
```

---

## Vault Map

| Directory | Role | Contents |
| :--- | :--- | :--- |
| [`00-HOME.md`](00-HOME.md) | **Command Hub** | Obsidian dashboard linking active work, rules, and recent sessions |
| [`01-Projects/`](01-Projects/_INDEX.md) | **Projects** | What is active, what is stopped, and notes on **JERRY** and others |
| [`02-Research/`](02-Research/_INDEX.md) | **Research Library** | Every topic looked up, grouped by subject: games, Blender, cars, ASCII art, agent skills, prompting |
| [`03-People/`](03-People/) | **People** | Context notes on collaborators and inspirations |
| [`04-Ideas/`](04-Ideas/_INDEX.md) | **Ideas & Backlog** | What may come next, and what waits for a decision |
| [`05-Preferences/`](05-Preferences/) | **Rules & Stack** | [Claude Rules](05-Preferences/Claude-Rules.md) · [Vault Rules](05-Preferences/Vault-Rules.md) · [Tech Stack](05-Preferences/Tech-Stack.md) |
| [`06-Sessions/`](06-Sessions/) | **Session Logs** | Curated history of engineering sessions ([Index](06-Sessions/_INDEX.md)) |
| [`07-Reference/`](07-Reference/) | **Reference** | [Engineering Standards](07-Reference/Standards/README.md) · [Installed Tools](07-Reference/Installed-Tools.md) · [API Key Locations](07-Reference/API-Key-Locations.md) |
| [`08-Templates/`](08-Templates/) | **Templates** | Reusable [Project Starter](08-Templates/Project-Starter/) kit, research & session templates |
| [`scripts/`](scripts/) | **Visuals & Tools** | Procedural 3D neural brain renderer ([`generate_brain.py`](scripts/generate_brain.py)) |

---

## Active Project

### 🐈 [JERRY](01-Projects/JERRY.md)

> **Status:** the room is finished for now, apart from polish. The original voice assistant is paused. Code: [`mayson208/jerry`](https://github.com/mayson208/jerry)

A 3D cat who lives in a penthouse on the desktop and reacts to real work. He sits at his desk while Claude Code researches, celebrates when it finishes, and earns play money for notes, research and merged pull requests. [See him move](https://github.com/mayson208).

| Part | Built with |
| :--- | :--- |
| **Room** | TypeScript, React, Three.js, React Three Fiber, XState |
| **Window and local server** | Python, pywebview |
| **Activity** | Claude Code hooks, sent to a server that only answers this PC |
| **Models and lighting** | Blender, driven by Python scripts |
| **His brain** | This vault, searched through the engine below |

---

## Memory Engine

A local search engine over this vault: heading-based chunks, SQLite keyword (BM25) plus vector search fused with RRF, and a token-budgeted result. Measured on a 40-question hand-labelled set: keyword search reaches Recall@5 0.94 on the test split; hybrid with a semantic embedder reaches 0.82. It cannot yet say "no answer". Usage, results table and limits: [`docs/ENGINE.md`](docs/ENGINE.md). MCP tool contract: [`docs/MCP.md`](docs/MCP.md).

```
python -m jerry_memory.cli search "how do I commit and push" -k 5
```

---

## Engineering Standards & Templates

- **[Engineering Standards](07-Reference/Standards/README.md)** — Reusable [Definition of Done](07-Reference/Standards/DEFINITION_OF_DONE.md) and [Token Efficiency](07-Reference/Standards/TOKEN_EFFICIENCY.md) playbooks applied across repositories.
- **[Project Starter Kit](08-Templates/Project-Starter/)** — Drop-in `CLAUDE.md` and `docs/` scaffold (`STATE.md`, `BACKLOG.md`, `decisions/`) for bootstrapping new projects cleanly.

---

## Automation

Lightweight, zero-dependency Python scripts keep the vault synced with every session:

| Script | Purpose | Command |
| :--- | :--- | :--- |
| [`memory_loader.py`](memory_loader.py) | Restores rules, tech stack, JERRY state, ideas, and session history into stdout | `python memory_loader.py` |
| [`memory_saver.py`](memory_saver.py) | Claude Code `Stop` hook — logs sessions and refreshes `00-HOME.md` | `python memory_saver.py` |
| [`scripts/check_vault.py`](scripts/check_vault.py) | Checks every note against the [Vault Rules](05-Preferences/Vault-Rules.md); runs before each commit and in CI | `python scripts/check_vault.py` |
| [`scripts/generate_brain.py`](scripts/generate_brain.py) | Procedurally renders the 3D rotating neural brain hero (`assets/jerry-brain.gif`) | `python scripts/generate_brain.py` |

```text
======================================================================
  JERRY-MEMORY — Claude Code Context Restore
  Loaded: 2026-12-21 11:46
======================================================================
  ▸ PREFERENCES & CLAUDE RULES
  ▸ TECH STACK
  ▸ PROJECT: JERRY AI ASSISTANT
  ▸ IDEAS & FUTURE PLANS
  ▸ SESSION LOG INDEX
======================================================================
  Memory loaded. JERRY is ready.
======================================================================
```

---

<div align="center">
<sub>Maintained by Mason · Auto-synced via Claude Code</sub>
</div>
