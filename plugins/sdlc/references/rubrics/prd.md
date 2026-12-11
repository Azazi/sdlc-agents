# PRD rubric

The quality bar for a PRD and the reviewer panel that checks it. Used by
[../process/review-panel.md](../process/review-panel.md).

## Quality criteria

A PRD meets the bar only when every criterion holds.

1. **Outcome goals**: goals are outcomes for users or the business, not features or outputs, and
   each has at least one metric.
2. **Traceable**: every requirement traces to a goal, and the traceability table has no orphans
   in either direction.
3. **Testable**: every functional requirement has Given/When/Then acceptance criteria covering the
   happy path and at least one edge or failure case; every non-functional requirement has a
   measurable threshold and a verification method; items with a lifecycle have their states and
   transitions listed.
4. **Unambiguous**: each requirement has one reading. No unquantified qualifiers ("fast",
   "simple", "secure", "scalable", "user-friendly", "real-time", "seamless") and no "etc.".
5. **What, not how**: no architecture, technology, or data-model choices unless they are stated
   constraints with a source.
6. **Explicit scope**: non-goals are listed with reasons, and every out-of-scope item from the
   inputs survives.
7. **Measurable success**: each metric has a baseline (or a plan to measure one), a target with a
   timeframe, a data source, and an owner; guardrail metrics are named.
8. **Complete non-functional coverage**: every category in the template is addressed or marked
   not applicable with a reason; privacy and security are never silently skipped when personal or
   financial data is involved, and the data inventory classifies every kind of data the product
   holds.
9. **Honest about the input**: ambiguous, contradictory, or untestable input statements appear in
   Requirements quality flags; outcome-changing contradictions are escalated, not resolved
   silently; nothing contradicts the discovery brief without saying so; every risk mitigation,
   kill signal, and condition in the discovery brief is carried forward, changed with a reason,
   or escalated, in the Carried from the discovery brief section.
10. **Incremental delivery**: launch phases reference requirement ids, have exit criteria, and the
    first phase is the smallest release that can move a goal metric.
11. **Readable cold**: an engineer or designer who was not in the conversation can start the
    architecture phase from this document alone.

## Panel

| id | name | focus |
|---|---|---|
| `principal-pm` | Principal product manager | Outcome framing, scope discipline, prioritization, whether the first release is genuinely minimal and still valuable. |
| `principal-engineer` | Principal engineer | Feasibility red flags, hidden complexity, implementation leaking into requirements, whether architecture can start from this document. |
| `qa-lead` | QA lead | Testability of every requirement, missing edge and failure cases, acceptance criteria a tester could run without asking. |
| `design-and-accessibility` | Design and accessibility lead | Journeys that make sense end to end, usability and accessibility requirements, states the requirements forgot (empty, error, loading, offline). |
| `security-and-privacy` | Security and privacy engineer | Data classification, abuse cases, authentication and authorization expectations, retention and deletion, regulatory exposure. |
| `data-analyst` | Data analyst | Metric definitions, baselines, instrumentation events, guardrails, whether success could actually be measured. |
| `red-team` | Adversarial red-teamer | Requirements that will be read two ways, scope that will creep, goals no requirement serves, and what the PRD avoids saying. |

At `standard` depth use at least `principal-pm`, `principal-engineer`, and `qa-lead`; at `deep`
depth use the full panel.
