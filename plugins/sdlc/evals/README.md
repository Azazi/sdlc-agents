# Evaluation suite

Behavioral tests for the sdlc phase agents, run with `claude plugin eval`. Each case is a folder
holding `prompt.md` (the input, with run limits in its frontmatter) and `graders/` (one criterion
per file). Phase cases run in `--autonomous` mode at `--depth quick`, so no person needs to answer
questions and cost stays bounded.

Evals are not part of CI: they call models, cost money, and need credentials. Run them locally
before merging any change to a skill, template, rubric, or process reference.

## Run

From the repository root:

```bash
claude plugin eval plugins/sdlc --no-publish --trust-plugin \
  --allow-tools Bash Write Edit WebSearch WebFetch \
  --max-cost-usd 30
```

- `--case <pattern>` runs a subset, for example `--case 'discover-*'`. Only `*` wildcards work
  (no braces or character classes), and only one `--case` is honored; run several commands to
  select unrelated cases.
- `--runs <n>` overrides the default of 3 runs per case; use `--runs 1` while piloting.
- Each case also runs a baseline arm without the plugin, and the report shows the difference.
- Results land in `plugins/sdlc/evals/results/`, which git ignores.

## Writing graders

- One criterion per grader, so a failure says exactly what is wrong.
- Prefer deterministic graders (`file_exists`, `regex`) for structure; use `llm` graders for
  judgment, and point them at the artifact file with `focus`.
- Every suite keeps at least one case where the skill should not produce anything.

## Cases

| Case | Input | What it checks |
|---|---|---|
| `discover-vague-idea` | a one-line idea | assumptions are logged rather than invented; calibrated recommendation |
| `discover-contradictory-brief` | a brief with conflicting requirements | contradictions are surfaced and escalated |
| `discover-well-specified-brief` | a detailed brief | the brief meets each rubric criterion |
| `discover-should-not-fire` | a general question | no artifact is produced |
