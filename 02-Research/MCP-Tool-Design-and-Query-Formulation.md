# MCP Tool Design & How LLMs Formulate Search Queries

**Topic:** Retrieval, memory & tokens
**Researched:** 2026-12-21
**Why:** Claude reaches JERRY's vault through `search_memory` and `get_linked_notes` (`docs/MCP.md`), meaning tool schemas and descriptions directly control both retrieval quality and upfront context token cost.
**Related:** [[Hybrid-Search-BM25-vs-RRF]] · [[Claude-Prompt-Caching-and-Context-Layering]] · [[High-Specificity-Prompting-Keywords]]
**Asked as:** build an MCP server · MCP tool description · design an MCP tool

---

## Summary
In Model Context Protocol (MCP) integrations, tool names, parameter schemas, and descriptions load into the model's context on **every turn** and act as micro-prompts governing how the LLM writes queries. Without guidance, LLMs often emit conversational questions or over-stuffed queries that degrade lexical search, or make redundant tool calls when outputs lack clear boundaries. Lean, intent-dense tool contracts improve first-try retrieval while minimizing per-turn schema overhead.

## Key Findings

### 1. Upfront Schema Tax vs. Runtime Payload Tax
- **Two-part token cost:** Per Anthropic's engineering guide *"Writing Effective Tools for Agents"*, MCP token spend splits into **static definition cost** (JSON schemas + descriptions sent on every request) and **dynamic response cost** (tool outputs appended to `messages` history for the rest of the conversation).
- **Context rot from tool bloat:** Loading many verbose tools simultaneously degrades tool-selection accuracy and eats attention budget before user input even begins. A 3-tool MCP server (`search_memory`, `get_linked_notes`, opt-in `log_session`) is near-ideal for low upfront overhead.

### 2. How LLMs Write Search Queries Against Keyword + Hybrid Engines
- **Natural-language habit:** Left unguided (`query: string`), an LLM frequently mirrors the user's phrasing (*"What did Mason decide about token counting in JERRY?"*).
- **Interaction with SQLite FTS5:**
  - If an FTS5 engine uses default implicit `AND` (SQLite FTS5 documentation), a single extra word (*"decide"*, *"Mason"*) absent from the target ADR causes **0 hits**.
  - Because JERRY sanitizes queries into quoted words joined by `OR` (`ADR-0007`), extra conversational words don't cause zero-hit failures, **but** domain synonyms missed by the user (e.g., searching `"abstention"` when the note says `"relevance floor"`) still hurt BM25 unless the LLM includes high-IDF domain terms.
- **Schema-level steering *(Opinion / Unverified on this vault)*:** Adding a brief hint to the `query` parameter description — e.g., *"3–8 specific technical terms, identifiers, or concepts; omit filler words"* — nudges Claude to emit high-IDF terms (`"token counting approximate tiktoken ADR"`) that boost both FTS5 BM25 and cross-encoder reranking.

### 3. Designing Responses for Multi-Step Graph Traversal
- **Semantic handles over opaque IDs:** Anthropic recommends returning human-meaningful identifiers that plug directly into follow-up tools. Because `search_memory` cites vault-relative note paths (`01-Projects/JERRY.md`) and `get_linked_notes` accepts those exact note IDs, Claude can hop across `[[wikilinks]]` in two lean calls instead of requesting a huge `token_budget=8000` dump upfront.
- **Prompt-injection enveloping:** Wrapping untrusted note text in randomized delimiter tags (`<<<MEMORY <16-hex-id> ... MEMORY <id>>>>` as in `docs/MCP.md`) prevents stored notes containing prompt examples or instructions from hijacking the agent's control flow.

## Important Details / Gotchas
- **Frozen tool schemas protect prompt cache:** In Anthropic's API, `tools` sits at the very top of the prompt-cache prefix (`tools` → `system` → `messages`). Dynamically altering tool descriptions or toggling tools mid-session invalidates the entire prompt cache (Anthropic Prompt Caching docs).
- **Budget accounting clarity:** If `token_budget=1500` caps passage bodies while citations and security envelopes add ~100–250 tokens on top, documenting that boundary (as `docs/MCP.md` does) prevents callers from over-allocating tight context budgets.

## Sources
- Primary references: Anthropic Engineering, *"Writing Effective Tools for Agents"*; Model Context Protocol specification (`modelcontextprotocol.io`); SQLite FTS5 Extension documentation (`sqlite.org/fts5.html`).
- Related vault research: [[02-Research/Hybrid-Search-BM25-vs-RRF|Hybrid-Search-BM25-vs-RRF]], [[02-Research/Claude-Prompt-Caching-and-Context-Layering|Claude-Prompt-Caching-and-Context-Layering]], [[02-Research/High-Specificity-Prompting-Keywords|High-Specificity-Prompting-Keywords]].

## How This Applies to Mason's Projects
- **Low-risk experiment for `mcp_server.py` (after `feat/memory-engine` lands):** Test A/B phrasing on `search_memory`'s `query` schema description using real Claude tool-call traces to see whether keyword-oriented query hints raise first-call `R@1` compared to raw conversational queries.
- **Keep tool count tiny:** Resist adding convenience MCP tools (`list_all_notes`, `read_full_vault`) when `search_memory` + `get_linked_notes` already cover retrieval and graph navigation with minimal schema tokens.
