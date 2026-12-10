# Phase loop

Every phase agent (discovery, PRD, architecture, ...) runs this loop. The phase skill supplies
five things; this file supplies everything else:

| Supplied by the phase skill | Example |
|---|---|
| `ARTIFACT`: artifact type and number | `prd`, number `02` |
| `REQUIRED_FACTS`: what must be known before drafting | target users, problem, success metrics |
| `TEMPLATE`: path to the artifact template | `references/templates/prd.md` |
| `RUBRIC`: path to the quality rubric and reviewer panel | `references/rubrics/prd.md` |
| `CAPABILITIES`: registry ids it uses, marked required or optional | required: none; optional: `issue_tracker`, `doc_store`, `product_analytics` |

Follow the steps in order. Escalation ([escalation.md](escalation.md)) may interrupt any step.

## 0. Load standards

Read [../standards/engineering.md](../standards/engineering.md) once per session. Its rules apply
to every artifact, whatever the user's own configuration says, unless the user's project defines
stricter rules; then the stricter rule wins.

## 1. Intake

Follow [intake.md](intake.md): resolve the arguments (mode, depth, inputs), load every input, and
identify the initiative slug.

## 2. Capabilities

Follow [capability-discovery.md](capability-discovery.md) for the phase's `CAPABILITIES` only.
Never block on a missing optional capability; fall back and note it. A missing required capability
is an escalation trigger.

## 3. Close the gaps

Check the loaded inputs against `REQUIRED_FACTS` and close the gaps as [intake.md](intake.md)
describes: ask (interactive) or assume and log (autonomous).

## 4. Research

Follow [research-loop.md](research-loop.md) with the depth from step 1. Research is read-only.

## 5. Draft

Write the artifact from `TEMPLATE`. Rules:

- Every template section is filled or explicitly marked `Not applicable: <reason>`.
- Every claim that came from research cites its source; every claim that came from an assumption
  references its entry in the assumption log.
- Write for the reader who was not in the conversation.

## 6. Review and revise

Follow [review-panel.md](review-panel.md) with `RUBRIC`. At `standard` and `deep` depth this step
launches the panel as independent subagents; it is not complete until they have returned. Revise the draft for every confirmed
finding at `MEDIUM` severity or above, or record why a finding is accepted as is. Unresolved
`CRITICAL` findings are an escalation trigger.

## 7. Approval

- **Interactive**: present a short summary (what the artifact decides, open questions, top risks)
  and the path to the full draft. Ask for approval, changes, or escalation. Loop on changes. Only
  explicit approval sets `status: approved`.
- **Autonomous**: never approve. Save as `status: draft` and list what a human must check.

## 8. Persist and hand off

Follow [artifact-contract.md](artifact-contract.md) to save the artifact and, if the user wants,
publish it. Write the frontmatter `outcome` as the contract describes. Report the artifact path,
its status, the outcome, open question and assumption counts, and the command for the natural
next phase; when the outcome is `back`, give instead the command of the phase that owns the artifact named
in `back_to` (for example `/sdlc:discover` for a discovery brief), with `--initiative`.

A run that stops early on a blocking escalation still does this step, with `result: escalated`.

## 9. Plugin feedback

Always run this step, after the hand-off. Did this run work around the plugin: a template
section or column that did not fit, a rubric criterion that could not be applied, an instruction
that was ambiguous or wrong, or the user saying the plugin got something wrong? If not, end here.
If so, and `plugin_feedback.offer` is not `false` in `.sdlc/config.yaml`, follow
[plugin-feedback.md](plugin-feedback.md).

## Final line in autonomous mode

In autonomous mode, after step 9, end the output with the outcome as one line of JSON, for tools
that read the output rather than the file. Print it as plain text, not inside a code block, with
nothing after it, so the JSON itself is the last line. For example (the block below only shows
the line; do not print its fences):

```text
{"sdlc_outcome": {"artifact": "docs/sdlc/shared-expenses/02-prd.md", "result": "drafted", "back_to": null, "reason": "Ready for approval; 2 open questions need the product owner.", "blocking_escalations": 0}}
```

The values match the artifact's frontmatter `outcome`.
