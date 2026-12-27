# Data engineering and analytics — professional AI prompts

**Topic:** Professional AI prompts
**Researched:** 2026-12-25
**Why:** Find precise language for sql modeling, spreadsheet cleanup, business intelligence, visualization.
**Related:** [[Professional-AI-Prompting]]
**Asked as:** SQL prompt · spreadsheet cleanup · data analysis prompt · dashboard prompt

---

## Summary

dbt’s cookbook specifies model purpose, inputs and output structure. OpenAI Academy demonstrates using supplied data for cleaning and charts. The checks below make results auditable.

**Published wording** · [“aggregates revenue by day”](https://docs.getdbt.com/guides/prompt-cookbook) — Make the row grain explicit before writing SQL.

## Key Findings

Original prompt adaptations by task. Replace bracketed inputs and use the check before accepting the result.

### SQL modeling

**Keywords** · row grain, join key, fanout, materialization, uniqueness

> Build [model] at one row per order. Aggregate payments before joining. Show duplicate keys and reconcile totals.

**Check** · Check a split payment and an unpaid order.

### Spreadsheet cleanup

**Keywords** · data dictionary, null rate, duplicate key, type coercion, audit trail

> Profile [sheet] before cleaning. Preserve raw values and leading zeros. Propose reversible changes with affected row counts.

**Check** · Blank, zero and unknown remain distinct.

### Business intelligence

**Keywords** · cohort, denominator, retention, time window, censoring

> Calculate week-four retention by signup week from [events]. Define active and exclude cohorts lacking four weeks of observation.

**Check** · Report counts alongside percentages.

### Visualization

**Keywords** · axis scale, unit, baseline, annotation, small multiples

> Plot [series] as one panel per region with shared units and scale. Label missing periods and annotate the largest observed change.

**Check** · Gaps stay visible and chart totals reconcile.

## Important Details / Gotchas

The quoted fragment comes from the linked source. Keywords include related professional vocabulary. The examples and checks are JERRY’s adaptations, with no benchmark or endorsement implied.

## Sources

- [How to use prompts for dbt Wizard · dbt Developer Hub](https://docs.getdbt.com/guides/prompt-cookbook)
- [Data analysis - Resource · OpenAI Academy](https://academy.openai.com/public/clubs/work-users-ynjqu/resources/data-analysis)
- [Using LLM-as-a-Judge For Evaluation: A Complete Guide – Hamel’s Blog](https://hamel.dev/llm-judge/)

## How This Applies to Mason's Projects

Search JERRY for “SQL modeling row grain” to retrieve a single example. Browse [[Professional-AI-Prompting|all niches]].
