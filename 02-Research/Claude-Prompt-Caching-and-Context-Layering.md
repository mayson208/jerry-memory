# Claude Prompt Caching & Context Layering Architecture

**Topic:** Retrieval, memory & tokens
**Researched:** 2026-12-21
**Why:** Understanding how Claude caches prompt prefixes and how context degrades over long coding/assistant sessions directly lowers API spend in Mason's Claude API apps and daily AI workflows (`TOKEN_EFFICIENCY.md`).
**Related:** [[MCP-Tool-Design-and-Query-Formulation]] · [[Token-Budgeted-Context-Packing]]
**Asked as:** prompt caching · cache cost · cheaper Claude API · cached tokens

---

## Summary
Anthropic's prompt caching works via **exact byte-for-byte prefix matching** across a strict hierarchy: `tools` → `system` → `messages`. Any dynamic change early in the hierarchy (such as injecting a live timestamp into a system prompt or toggling MCP tools mid-chat) invalidates every cached token after that point. Layering static context first and isolating volatile memory retrievals at the tail of `messages` yields up to ~90% input-token cost savings on cached prefixes while preventing multi-turn context rot.

## Key Findings

### 1. The Strict Prefix Hierarchy (`tools` → `system` → `messages`)
- **Evaluation order:** Per Anthropic's Prompt Caching documentation, Claude constructs the cacheable prefix in fixed sequence:
  1. **`tools`** (MCP and custom tool JSON schemas)
  2. **`system`** (system instructions and static project/persona context)
  3. **`messages`** (conversation history and tool results, turn by turn)
- **Cascading invalidation:** Modifying a tool description invalidates `tools`, `system`, and all `messages`. Modifying `system` preserves `tools` but invalidates `system` and all `messages`. Appending a new user turn or `search_memory` output at the end of `messages` keeps the entire prior prefix warm.

### 2. Cost Math, Minimum Thresholds, and TTL Mechanics
- **Multipliers (Anthropic pricing docs):**
  - **5-minute TTL cache write:** `1.25×` base input token price (+25% one-time surcharge).
  - **1-hour extended TTL cache write:** `2.0×` base input token price.
  - **Cache read (hit):** `0.10×` base input token price (**90% discount**, or even lower on newer model tiers).
- **Break-even point:** With a `1.25×` write and `0.10×` read, two total turns cost `1.25 + 0.10 = 1.35×` vs. `2.00×` uncached — **prompt caching pays off on the very first reuse (turn 2)** and resets the 5-minute TTL timer on every hit.
- **Minimum token floor:** Prefixes shorter than a model's minimum threshold (`512`, `1,024`, `2,048`, or `4,096` tokens depending on the exact Claude model tier) silently skip caching without error (`cache_creation_input_tokens: 0`).

### 3. Static Baseline Memory vs. On-Demand MCP Retrieval
- **Two-tier memory pattern:**
  - **Tier 1 (Cached `system` prefix):** Core identity, permanent rules, and a compact index/state summary (`STATE.md` or core `memory_loader.py` identity block) that stays **byte-identical** for the entire session.
  - **Tier 2 (Dynamic `messages` tail):** Task-specific vault passages fetched on demand via `search_memory` (`~1,480` approx tokens) only when needed.
- **Why dumping the whole vault into `system` still loses despite caching:** Even at a 90% cost discount, stuffing 18,000 tokens of unrelated notes into every turn dilutes transformer attention (Liu et al., 2023) and shrinks available working room for code diffs and test outputs.

## Important Details / Gotchas
- **The hidden timestamp bug:** Putting `Current time: 2026-12-21T20:44:11` (down to seconds/minutes) inside the **top** of a `system` prompt busts the cache on every single API call! Put static instructions first, place a `cache_control` breakpoint after them, and append per-turn metadata *after* the breakpoint or in the latest user message.
- **Deterministic JSON serialization:** In Python Claude API apps, dict key ordering or non-deterministic set iteration (`", ".join(set_of_tags)`) when building tool lists or system blocks randomly breaks byte-for-byte prefix equality; always `sort()` dynamic lists used in prompts.
- **Compaction invalidates `messages` cache intentionally:** Running `/compact` (`TOKEN_EFFICIENCY.md` §5) replaces bloated `messages` history with a short state summary. That triggers one fresh `messages` cache write (`TOOLS` + `SYSTEM` remain cached) in exchange for shedding tens of thousands of exploratory read/log tokens from every future turn.

## Sources
- Primary references: Anthropic API Documentation, *"Prompt Caching"*; `07-Reference/Standards/TOKEN_EFFICIENCY.md`.
- Related vault research: [[02-Research/MCP-Tool-Design-and-Query-Formulation|MCP-Tool-Design-and-Query-Formulation]], [[02-Research/Token-Budgeted-Context-Packing|Token-Budgeted-Context-Packing]].

## How This Applies to Mason's Projects
- **JERRY Python / PyQt5 Claude API client design:** Structure requests with frozen `tools` first, static JERRY persona + pinned core memory block in `system` with `cache_control: {"type": "ephemeral"}`, and dynamic clock/vault-search results in `messages`. Log `cache_read_input_tokens` vs. `cache_creation_input_tokens` from `response.usage` in debug telemetry to catch accidental cache-busting bugs immediately.
- **Daily coding workflow:** Confirms why `TOKEN_EFFICIENCY.md`'s *"one task per fresh session, or `/compact` after heavy exploration"* saves money even with prompt caching — uncached output generation and attention degradation still scale with noisy context.
