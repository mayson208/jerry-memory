# Sales and customer success — professional AI prompts

**Topic:** Professional AI prompts
**Researched:** 2026-12-25
**Why:** Find precise language for account planning, pipeline review, customer support, customer retention.
**Related:** [[Professional-AI-Prompting]]
**Asked as:** sales prompt · customer support prompt · customer retention

---

## Summary

Google’s examples connect account evidence with pitches, policy checks and service cases. OpenAI demonstrates pipeline analysis against a CRM export.

**Published wording** · [“last 90 days of support”](https://cloud.google.com/gemini/resources/prompt-guide) — Bound account history to a relevant period.

## Key Findings

Original prompt adaptations by task. Replace bracketed inputs and use the check before accepting the result.

### Account planning

**Keywords** · discovery, stakeholder map, buying trigger, objection, decision criteria

> From [account notes], map stakeholder priorities and unresolved objections. Draft one discovery question per unknown decision criterion.

**Check** · Separate customer statements from sales assumptions.

### Pipeline review

**Keywords** · stage aging, stalled deal, win rate, forecast, next action

> Using [CRM snapshot], identify deals exceeding [stage threshold]. Last contact and next commitment must come from dated records.

**Check** · Missing timestamps remain unknown.

### Customer support

**Keywords** · policy exception, eligibility, escalation, resolution, empathy

> Draft a reply from [ticket] and [policy]. Acknowledge the impact, cite the applicable rule internally and offer one authorized next step.

**Check** · No promise of an unapproved refund.

### Customer retention

**Keywords** · churn signal, renewal risk, satisfaction score, support history, root cause

> Group [renewal notes] by stated reason and suspected risk. Give one de-identified excerpt per group and one recovery question.

**Check** · Do not count multiple tickets as separate customers.

## Important Details / Gotchas

The quoted fragment comes from the linked source. Keywords include related professional vocabulary. The examples and checks are JERRY’s adaptations, with no benchmark or endorsement implied.

## Sources

- [Prompt guide for Gemini Agent · Google Cloud](https://cloud.google.com/gemini/resources/prompt-guide)
- [Prompting - Resource · OpenAI Academy](https://academy.openai.com/en/public/clubs/work-users-ynjqu/resources/prompting)

## How This Applies to Mason's Projects

Search JERRY for “Account planning discovery” to retrieve a single example. Browse [[Professional-AI-Prompting|all niches]].
