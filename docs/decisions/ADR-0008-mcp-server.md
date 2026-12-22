# ADR-0008: MCP server

Status: accepted, 2026-12-21 (Phase 3; full specification in `docs/MCP.md`)

**Decision.** A stdio server on the official `mcp` SDK (extra `[mcp]`) with `search_memory`,
`get_linked_notes` and `log_session`. The last one is off unless started with
`--enable-log-session`, and can only append to today's file in `06-Sessions/`. It never runs git.

**Why.** Stdio needs no port or authentication. Notes may contain pasted web text, so read results
are labelled as untrusted data. Writing is opt-in because the Stop hook publishes whatever is in the
vault.

**Consequences.**
- Labelling lowers the risk of prompt injection but does not remove it. The write tool's narrow
  scope is the real limit on damage.
- With logging on, a model can put text on GitHub through the Stop hook. The tool description must
  warn against secrets.

**Architect's notes.**
- The envelope marker is random per call, so note text cannot close it early.
- Callers cannot choose the date or path, which rules out path traversal by design; the symlink
  check stays as a second barrier.
- The idempotency key is derived from the content, so a retry needs no extra parameter.
