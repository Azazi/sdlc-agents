# Plugin feedback

How any sdlc agent reports a problem with **this plugin itself** (a skill, template, rubric,
reviewer agent, or process file) to the plugin's maintainers. It never reports problems with the
user's project; those belong in the project's own artifacts and trackers.

## When there is something to report

Report only a defect or gap in the plugin, backed by what happened in this session:

- the user overrode or rewrote a template section because it did not fit;
- you worked around a template yourself: added a section or column it lacks, or put content in a
  field meant for something else;
- a review finding matched no rubric criterion, or a criterion was impossible to apply;
- a required fact kept coming back unknown, or the skill asked for something the user had
  already given;
- an instruction was ambiguous, contradicted another file, or pointed to a path that did not
  resolve;
- the user said the plugin got something wrong.

A preference about the user's own project, a one-off model mistake that the plugin's instructions
already forbid, and anything you cannot tie to a specific plugin file are not reports.

## What a report contains

A report describes the plugin, never the project. It contains only:

| Field | Content |
|---|---|
| Title | `<skill>: <the problem in a few words>` |
| Plugin version | from the plugin manifest |
| Skill and phase | for example `prd`, step 6 of the phase loop |
| Plugin file | the template section, rubric criterion, or process step involved, by path and heading |
| What happened | the plugin's behavior, in generic terms |
| Expected | what the plugin should have done |
| Suggested fix | a concrete change to the named plugin file |

Before showing a report, check every field and remove anything that came from the project: names
of the organization, product, initiative, people, customers, or systems; file paths, code, and
excerpts from the project's artifacts; metrics, dates, and URLs that belong to the project; and
any secret or personal data. Rewrite such details generically, for example "an internal
command-line tool" instead of its name. If the report cannot be written without project details,
do not write it.

## When the user remarks on the plugin during a run

Acknowledge it in a few words, add it to your task list (so it survives a long session), and keep
working on the phase. Do not draft or file anything then; it is handled at the end of the run.

## Offering it at the end of a run

Every phase and delivery run ends by checking this, unless `plugin_feedback.offer` is `false` in
`.sdlc/config.yaml` (it is on by default):

1. If nothing in this run is a signal from the list above, say nothing.
2. Otherwise draft one report for the strongest signal and run the project-details check.
3. **Interactive**: after the run's own summary, offer it in one line, for example "This run hit
   a gap in the plugin's spec template; want to see a report for its maintainers?". On yes,
   continue as below; on no, drop it. Ask at most once per run.
4. **Autonomous**: append it to the local file as below and add one line about it to the final
   summary.

## Where it goes

Resolve the plugin's repository, in order:

1. `plugin_feedback.repository` in the project's `.sdlc/config.yaml`, if set;
2. the source repository recorded for the marketplace this plugin was installed from (for example
   the git remote of the marketplace's local copy);
3. interactive: ask the user; autonomous: none.

Then, **interactive**, show the full report and the resolved repository, and offer:

- **open an issue now**, only if a tool that can create issues on that repository is available.
  First search the repository's open issues for the same problem; if one matches, offer a comment
  on it instead of a new issue. Act only on explicit approval of the exact text and destination.
- **open it in the browser**: give a link that opens the repository's new-issue form with the
  title and body filled in, for the user to review and submit, using the repository's plugin
  feedback issue form if it has one;
- **keep it local**: append it to `<artifacts_dir>/plugin-feedback.md` (`docs/sdlc` by default).

**Autonomous**: never post anything and never open a browser. Append the report to the local file
and mention it in the final summary.

Whatever the choice, the phase artifact never includes or mentions the report, the plugin, or
its template: a section you added beyond the template stays in the artifact as ordinary content,
without a note about why. Never let reporting delay or change the phase's own work.
