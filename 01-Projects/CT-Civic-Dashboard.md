# CT Civic Dashboard — Project Brief

**Repo:** https://github.com/mayson208/ct-civic-dashboard
**Local path:** `C:\Users\Rachel\Desktop\Coding\ct-dashboard` (folder name differs from repo name)
**Built:** 2026-06-26 (all 31 commits in a single day)
**Stack:** React 19 · TypeScript · Vite · Tailwind · Recharts · TanStack React Query · Axios
**Size:** ~8,600 lines across 34 page components

---

## What It Is

A single-page React dashboard that visualizes Connecticut state government data across 34 policy
domains. It was built as a **portfolio piece targeting a State of Connecticut IT Project Manager
role** — the About page says so explicitly. That framing explains the design: half the pages are
civic data analytics, half are PM governance tooling (risk register, RAG portfolio roll-up, grant
burn tracking, contract expiration monitoring).

## Architecture

- **No router.** `App.tsx` holds a `TabId` union of 34 ids and conditionally renders one page
  component. Tab state lives in `useState`; keys `1`–`9` switch tabs via a `keydown` listener.
- **Data layer:** `src/api/socrata.ts` wraps the Socrata SODA API (`data.ct.gov/resource/<id>.json`)
  with typed `$limit/$offset/$where/$order/$select/$q` query building and 6 typed row interfaces.
- **Caching:** `src/hooks/useSocrataData.ts` exposes six React Query hooks with 1-hour `staleTime`
  (24h for town profiles).
- **Graceful degradation:** `fetchWithFallback` catches API failure *or* an empty result and
  silently substitutes mock data from `src/api/mockData.ts`, so the UI never shows a broken state.
- **Pages are self-contained:** each owns its own fetching, filter state, and chart set.

## Live vs. Static Data — Know This Before You Demo

| Category | Count | Detail |
| :--- | :--- | :--- |
| Pages wired to the live API | 11 | Overview, Labor, Budget, Education, Public Safety, Town Profiles, Public Health, Town Compare, Exec Summary, Alerts, About |
| Pages using hardcoded CT agency statistics | 23 | Transportation, Pension, Cybersecurity, Broadband, Criminal Justice, etc. |

The static pages use real published figures (CT DEEP, PURA, CHFA, BLS, BEA, Census ACS) typed
directly into the component as constants — they are not fabricated, but they are also not live.

## Known Issues (verified 2026-12-21)

1. **`npm run build` fails — 183 TypeScript errors across 32 files.**
   - 103 × TS6133 (unused imports — mostly Recharts components imported but never used)
   - 72 × TS2322 (Recharts `Formatter<ValueType, NameType>` type incompatibility)
   - The TS2322 wave is **dependency drift**: `package.json` uses caret ranges, so `recharts ^3.9.0`
     and `typescript ~6.0.2` floated upward and changed the tooltip formatter signature.
   - A stray comma in `TransportationPage.tsx:96` (`icon="🏗", color="blue"`) was a hard JSX parse
     error that masked the other 182 — fixed in commit `58c40fb`.
2. **4 of 6 Socrata dataset IDs now return HTTP 404** — `n7iy-f2vf` (unemployment), `cyay-hrve`
   (spending), `73jg-3sby` (crashes), `ukr5-vzdz` (town profiles). Only `rf3k-f8fg` (COVID) and
   `9k2y-kqxn` (graduation) still resolve. The fallback logic hides this, so those pages render
   mock data while the header still shows a green "data.ct.gov connected" badge.
3. **README is still the stock Vite template** — no project description, screenshots, or quickstart.
4. **No tests, no CI.**

## Recruiter Talking Points (accurate)

- "Integrated a live government open-data API (Socrata SODA on data.ct.gov) with a typed query
  builder and React Query caching, plus a fallback layer so the dashboard degrades to cached
  sample data instead of erroring when an upstream dataset is retired."
- "Shipped 34 self-contained analytics pages in TypeScript — ~8,600 lines — covering labor, budget,
  education, public safety, housing, broadband, transportation, pension, and behavioral health."
- "Built PM governance tooling on top of the data: a 5×5 risk register, threshold-based governance
  alerts, a $3.5B federal grants tracker (ARPA/IIJA/IRA) with expenditure-pace flagging, an IT
  contract expiration monitor, and a portfolio RAG roll-up."
- **Honest framing to lead with:** "It's a front-end analytics prototype — the governance pages use
  published agency figures rather than live feeds, and since four of the upstream datasets were
  retired I'd rebuild the data layer with a validated schema and contract tests if I took it
  further." Saying this *before* they find it reads as judgment, not as an excuse.

## To Make It Demo-Ready (in priority order)

1. Pin dependency versions and clear the 183 build errors — a repo that won't build is worse than
   no repo.
2. Write a real README: screenshot, what it does, architecture diagram, quickstart, and an explicit
   live-vs-static data note.
3. Re-map the 4 dead dataset IDs and surface the fallback state in the UI (badge should read
   "sample data" when fallback fires, not "connected").
4. Deploy to Vercel/Netlify and put the live link at the top of the README.
5. Add Vitest coverage for the query builder and fallback logic.

## Related

- [[GitHub-Portfolio-Review]] — portfolio strengths/weaknesses tracker
