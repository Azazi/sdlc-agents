# Intake

How a phase agent reads its input and closes gaps before it researches or drafts anything.

## Arguments

| Argument | Values | Default |
|---|---|---|
| mode | `--interactive`, `--autonomous` | interactive; autonomous when no way to ask the user exists (for example a headless run) |
| depth | `--depth quick`, `--depth standard`, `--depth deep` | standard |
| initiative | `--initiative <kebab-case-slug>` | inherited from a prior artifact, else derived (see below) |
| inputs | free text, file paths, URLs, prior artifact paths, issue references | the newest approved artifact of the previous phase for the same initiative, if one exists |

Report the resolved mode, depth, and inputs in one line before continuing.

## Load every input

| Input | How to load |
|---|---|
| Free text | Use as given. |
| Local file | Read it in full. If it carries `sdlc:` frontmatter, it is a prior artifact; see below. |
| URL | Fetch it with an available web capability. If it needs authentication, use a discovered capability that can read it; otherwise ask the user to paste the content. |
| Issue or ticket reference | Read it through the `issue_tracker` capability, including comments and linked items. |
| Prior artifact | Read it and its own `inputs`. If its `status` is not `approved`, or its `approved_by` starts with `automated:`, say so; proceed only if the user agrees, and record that as an assumption. |

Never invent the content of an input that failed to load. Report the failure and ask for the
content, or (autonomous) continue without it and log the gap.

## Initiative slug

Use `--initiative` when given. Otherwise reuse the `initiative` of any prior artifact, or derive a short kebab-case slug from the
subject and confirm it (interactive) or record it (autonomous). All artifacts of one initiative
share the slug.

## Close the gaps

Build a checklist from the phase's `REQUIRED_FACTS`. Mark each fact **known** (with its source),
**inferable** (with the inference), or **unknown**.

**Interactive mode**

- Ask only about unknown facts and inferences you are not confident in. Never ask what the inputs
  already answer.
- At most 4 questions per batch, and at most 3 batches before the first draft. Breadth before
  depth: ask first about what changes the shape of the artifact.
- Prefer multiple-choice questions with clickable options when the environment supports them;
  put the recommended option first and say why. Always allow a free-form answer.
- Without a structured question tool, ask numbered plain-text questions with lettered options.
- Anything still unknown after the batches goes to **Open questions** in the artifact, not to
  more questions.

**Autonomous mode**

- Ask nothing. For each unknown fact choose the most defensible assumption and add it to the
  assumption log:

| # | Assumption | Rationale | Impact if wrong | How to verify |
|---|---|---|---|---|

- If an unknown fact is blocking (no defensible assumption exists), follow
  [escalation.md](escalation.md).
