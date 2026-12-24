# GitHub Portfolio & AI Engineering Career Review

> Living tracker of strengths, weaknesses, and high-ROI portfolio improvements for AI Engineering roles.
> **Last updated:** 2026-12-21

---

## Core Positioning

**Target Role:** AI / Applied AI / Systems Engineer  
**Differentiated Niche:** Hybrid LLM + Security Operations (`soc-assistant`, `soc-log-classifier`), Voice/Agentic Desktop Systems (`JERRYBOT`, `jerry-memory`), and Full-Stack TypeScript/React Products (`command-center`, `property-evaluator`).

### Timeline & Phase — read this before prioritizing anything

**Not applying to jobs yet.** Current phase is portfolio *building*, not portfolio *presentation*.
Community college for AI engineering starts **fall 2027**, with a bachelor's to follow.

This means roughly a **9-month runway before school** and longer before applications. Prioritize
accordingly:

- **Depth and learning value > recruiter-facing polish.** Finishing hard things beats cosmetic cleanup.
- **No urgency framing.** Nothing here is time-critical; "recruiters will see this" is not a live concern.
- **Favor work that compounds into coursework** — math foundations, ML fundamentals, evaluation rigor.
- Profile polish (bio, pins, READMEs) is now **low priority / already good enough** — revisit ~6 months
  before applying, not now.

---

## Strengths (Keep Doubling Down)

- **Serious automated test discipline:** Verified `416` passing pytest tests in `soc-assistant`, `118` passing Vitest tests in `command-center`, full ML evaluation/tests in `soc-log-classifier`, and mocked `pytest` + CI in `JERRYBOT`.
- **Production-minded AI safety & guardrails:** Hybrid deterministic + LLM architecture (`soc-assistant` citation validation + untrusted log handling; `command-center` workspace boundary & allowlisted env subprocess guardrails; `soc-log-classifier` leakage-free group splits & advisory framing).
- **Multi-stack range:** Ships across Python AI/ML pipelines, TypeScript/React 19/Express 5/SQLite, Electron, PyQt5, and Java/Spring Boot.
- **End-to-end product builder:** Builds complete, runnable tools (desktop HUDs, dashboards, persistent memory vaults, offline mock providers) rather than isolated notebooks.

---

## Weaknesses & Growth Areas (Track & Close)

| Area | Status | Notes / Next Step |
| :--- | :--- | :--- |
| **GitHub Signal-to-Noise** | ✅ Done | Privatized 17 empty/early/scrapped repos (including `AiWritingAssistant`); 8 clean public repos remain |
| **Profile README & Repo Metadata** | ✅ Done | Created [`mayson208/mayson208`](https://github.com/mayson208/mayson208) + added descriptions & topics to all flagships |
| **GitHub Bio & Pinned Repos** | ⏳ 1-min manual | Paste bio in GitHub Settings → Profile (`gh` token lacks `user` scope) and pin top 6 repos |
| **JERRYBOT Tests & CI** | ✅ Done | Added mocked `pytest` suite (`6 passed`) + GitHub Actions CI + badge |
| **Command Center Docs** | ✅ Done | Added architecture & quickstart `README.md` (`118` Vitest tests verified); ready to open-source when desired |
| **Live Demos & Visual Proof** | 🔄 Next | Add a 15s demo GIF to `JERRYBOT`; deploy `property-evaluator` to Vercel or GitHub Pages |
| **TS Frontend CI** | 🔄 Next | Add GitHub Actions lint/build/test workflow to `property-evaluator` |
| **AI Evaluation & Benchmarking** | 🔄 **Top priority** | Still the single biggest gap for AI engineering. Build an eval harness: prompt regression tests, precision/recall, latency & cost per call, hallucination checks |
| **Measured Retrieval / RAG** | 🔄 Next | No RAG system with *reported* retrieval quality (recall@k, chunking ablations) — high learning value and compounds into coursework |

---

## Flagship Public Portfolio

| Repo | Verified Tests | Role in Portfolio |
| :--- | :---: | :--- |
| [`soc-assistant`](https://github.com/mayson208/soc-assistant) | `416` pytest + CI | **#1 Flagship** — Hybrid rule + Claude SOC analyst with screenshots, Mermaid diagram & `docs/DEMO.md` |
| [`soc-log-classifier`](https://github.com/mayson208/soc-log-classifier) | `pytest` + CI | **#2 Flagship** — Standalone ML log classifier with leakage-aware splits, model card & measured evals |
| [`JERRYBOT`](https://github.com/mayson208/JERRYBOT) | `6` mocked pytest + CI | **#3 Flagship** — Voice AI desktop HUD (Porcupine, Whisper, Claude, ElevenLabs) |
| [`jerry-memory`](https://github.com/mayson208/jerry-memory) | Verified scripts | **#4 Flagship** — Persistent AI second brain with 3D rotating neural brain hero |
| [`property-evaluator`](https://github.com/mayson208/property-evaluator) | — | **Full-Stack Depth** — 84-commit TypeScript/React property evaluation app |
| [`command-center`](https://github.com/mayson208/command-center) *(private)* | `118` Vitest | **Future Flagship** — Multi-provider local AI agent workspace (Express 5, React 19, SQLite, SSE) |

---

## Progress Log

- **2026-12-21:** Completed full GitHub portfolio overhaul:
  - Privatized 17 noisy/empty/accidental public repos (including `AiWritingAssistant`).
  - Created GitHub Profile README ([`mayson208/mayson208`](https://github.com/mayson208/mayson208)) and added descriptions/topics across flagship repos.
  - Added quick-navigation bar & test badge (`416 passing`) to `soc-assistant`; synced `soc-log-classifier` with `origin/main` (already includes measured evals, model card, and architecture docs).
  - Added mocked `pytest` suite (`6 passing`) + GitHub Actions CI + badge to `JERRYBOT`.
  - Added accurate architecture & quickstart `README.md` (`118` Vitest tests verified) to `command-center`.
- **2026-12-21 (later):** Recalibrated the whole tracker after Mason clarified they are **not applying yet** —
  portfolio-building phase, community college for AI engineering in **fall 2027**. Shifted priorities from
  recruiter-facing polish to depth and learning value.
  - Audited `ct-civic-dashboard`: fixed a JSX parse error (`58c40fb`) that masked 182 further TS errors,
    confirmed the build fails (183 errors / 32 files), and verified 4 of 6 `data.ct.gov` dataset IDs return
    HTTP 404. Wrote the full brief to [[CT-Civic-Dashboard]].
  - **Made `ct-civic-dashboard` private** (reversible; not deleted). Public portfolio now **7 repos**.

---

## Retired / Private (Not Part of the Public Portfolio)

| Repo | Date | Reason |
| :--- | :--- | :--- |
| [`ct-civic-dashboard`](https://github.com/mayson208/ct-civic-dashboard) | 2026-12-21 | Made **private**, not deleted. Built in one day for a *CT IT Project Manager* application — off-target for AI engineering. `npm run build` fails with 183 TS errors from dependency drift, 4 of 6 Socrata dataset IDs now 404, 23 of 34 pages are hardcoded constants, README is still the stock Vite template. Decision: not worth the repair time; Mason isn't passionate about it. Full audit: [[CT-Civic-Dashboard]] |

---

## Next Project Candidates (Ranked by Learning Value)

Chosen for depth and overlap with upcoming AI engineering coursework, **not** for recruiter optics.

1. **Eval harness** — prompt regression suite, precision/recall, latency & cost per call, hallucination
   checks. Biggest differentiator in AI engineering and almost nobody builds one.
2. **Retrieval system with measured quality** — report recall@k and show how chunking/embedding choices
   changed it. Not another chatbot.
3. **Finish `soc-log-classifier`** — already has measured evals, a model card, leakage-aware splits, and
   66 passing tests. A *finished* ML lifecycle beats a fresh start.
4. **Open-source `command-center`** — 118 Vitest tests already passing; polished, it's the full-stack
   TypeScript flagship that balances the Python repos.
5. **Tests + CI + demo GIF for `JERRYBOT`** — converts it from creative side project to production-minded
   agent system.

---
