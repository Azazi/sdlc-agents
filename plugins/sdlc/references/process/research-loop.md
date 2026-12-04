# Research loop

Iterative, read-only research that runs until it stops producing new findings.

## Depth

| Depth | Max rounds | Parallel researchers per round |
|---|---|---|
| quick | 1 | up to 3 |
| standard | 3 | up to 5 |
| deep | 10 | up to 8 |

## 1. Build the agenda

A numbered list of questions to resolve and sources to check. Include at minimum:

- every unknown or inferable fact left after intake;
- every document, ticket, file, or system the inputs reference (each must actually be read);
- implicit gaps: what an artifact of this type should cover that the inputs do not mention;
- precedent: prior artifacts, ADRs, and code in the project touching the same area;
- external authoritative sources for any cited standard, regulation, market claim, or technology.

## 2. Run rounds

For each round, give every agenda item to a researcher. Use the most capable mechanism available:

1. a workflow or orchestration tool that runs subagents in parallel, if the environment has one;
2. otherwise parallel subagent calls (for example several Agent tool calls in one message);
3. otherwise research the items yourself, one after another.

Each researcher receives the item, a two-sentence summary of the initiative, and this instruction:
use only read-only tools (local files, code search, web search and fetch, and read operations of
any discovered capability) and return exactly:

```yaml
source: <file path, URL, or tool and query>
finding: <what was found, specific, with evidence>
confidence: high | medium | low   # high = direct evidence, medium = inferred, low = assumption
open_questions: [<new questions this raises>]
```

## 3. Converge

- Drop findings whose source and substance duplicate an earlier finding.
- The next round's agenda is the new, not yet asked `open_questions`.
- Stop after two consecutive rounds with no new findings, or at the depth's maximum.

## 4. Synthesize

Group findings by the artifact section they inform. Keep the source with every finding. Findings
with `low` confidence become assumptions (logged) or open questions, never stated facts.
Conflicting findings from credible sources are a candidate escalation; see
[escalation.md](escalation.md).
