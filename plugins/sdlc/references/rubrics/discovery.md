# Discovery brief rubric

The quality bar for a discovery brief and the reviewer panel that checks it. Used by
[../process/review-panel.md](../process/review-panel.md).

## Quality criteria

A brief meets the bar only when every criterion holds.

1. **Problem before solution**: the problem statement names no product, feature, or technology.
2. **Specific users**: segments are concrete enough to recruit five of them for interviews.
3. **Evidence is separated from belief**: every factual claim has a source; everything else is in
   the assumption log with how to verify it.
4. **Honest sizing**: for an `opportunity`, the estimate is a range, shows its method, and names
   its most sensitive inputs. For any type, no invented market figures.
5. **Real alternatives**: for an `opportunity`, the landscape includes "do nothing" and manual
   workarounds, not only named competitors. For other types, the Problem or Users section names the
   current workaround.
6. **Ranked unknowns**: three to five critical unknowns, ranked, each typed (value, viability,
   feasibility, usability).
7. **Falsifiable plan**: every critical unknown has a method, a validating signal, and a kill signal.
8. **Explicit recommendation**: pursue, investigate further, or stop, with the deciding reason and
   a stated confidence. When the brief compares options, the ranking follows from scores against
   the stated success measures under a stated rule, is checked under at least one other plausible
   weighting, and the weighting is confirmed by the decision owner or escalated. Every option is
   scored under the same stated basis, so unbuilt capability is not credited as if it were shown,
   and the ranking notes when a tie or gap comes from the score cap rather than from evidence.
9. **No premature solutioning**: no feature lists, architectures, or roadmaps; those belong to
   later phases. Structure or method the owner has explicitly decided is not solutioning: it is
   recorded in the Decision register with who decided it.
10. **Readable cold**: someone who was not in the conversation can act on the brief.
11. **Fits the initiative type**: the type is recorded and matches the input, and the sections
    follow it. A `decided` brief does not argue worth doing again, and every pending decision in
    its Decision register has an owner and a date.

## Panel

| id | name | focus |
|---|---|---|
| `skeptical-investor` | Skeptical investor | Is the opportunity real, large enough, and timely? Is "why now" a genuine change or a rationalization? Would you fund the evidence plan? |
| `principal-pm` | Principal product manager | Problem clarity, user specificity, jobs to be done, evidence quality, whether the unknowns are the right ones and correctly ranked, and whether a ranking of options follows from scores given on the same basis to every option. |
| `customer-advocate` | Customer advocate | Would the named users actually care? Are workarounds and switching costs understood from the user's side? Is anyone excluded or harmed? |
| `market-analyst` | Market analyst | Accuracy and completeness of the landscape, sizing method and arithmetic, differentiation defensibility, sourcing of every market claim. |
| `principal-engineer` | Principal engineer | Hidden feasibility risk, build-buy-partner reasoning, dependencies on third parties, anything that makes the opportunity technically implausible. |
| `risk-and-compliance` | Risk and compliance lead | Regulatory, legal, privacy, security, and ethical exposure; data the opportunity would require and its obligations. |
| `domain-owner` | Domain owner | For `internal` and `decided`: does the brief reflect how the existing system and process really work, are sources of truth and coverage right, and are decisions already made recorded correctly? |
| `downstream-consumer` | Downstream consumer | For `internal` and `decided`: can the people and phases that use this work act on it? Is the hand-off clear, are pending decisions owned and dated, and is anything they need missing? |
| `red-team` | Adversarial red-teamer | The strongest argument that this fails. Wishful assumptions, survivorship bias, motivated reasoning, and what the brief avoids saying. |

For an `opportunity`, at `standard` depth use at least `principal-pm`, `skeptical-investor`, and
`red-team`; at `deep` depth use every persona except `domain-owner` and `downstream-consumer`.

For `internal` and `decided`, replace `skeptical-investor` and `market-analyst` with
`domain-owner` and `downstream-consumer`: at `standard` depth use at least `principal-pm`,
`domain-owner`, and `red-team`; at `deep` depth use every persona except `skeptical-investor` and
`market-analyst`.
