---
name: feedback
description: Report a problem with the sdlc plugin itself (a skill, template, rubric, or reviewer that did not fit or got something wrong) to its maintainers, as a generic report with no project details that the user can file as an issue, open in the browser, or keep locally.
argument-hint: "[what went wrong] [--autonomous]"
disable-model-invocation: true
---

# sdlc feedback

Turn a problem with this plugin into a report its maintainers can act on, without leaking
anything about the user's project.

## Locate the plugin's references

All paths below are under `${CLAUDE_PLUGIN_ROOT}/references/`. If that variable did not resolve,
find the directory by searching for `references/process/plugin-feedback.md` under the installed
plugin.

## Steps

1. Read `${CLAUDE_PLUGIN_ROOT}/references/process/plugin-feedback.md` and follow it for
   everything below.
2. Work out what went wrong from the arguments and this session. Interactive: if it is unclear,
   ask one short question. Autonomous: use what you have.
3. Find the plugin file involved: read the skill, template, rubric, or process file and name the
   section, criterion, or step. If the problem is not in the plugin (it is about the user's
   project, or the plugin's instructions already cover it), say so and stop without a report.
4. Draft the report with exactly the fields the procedure lists, then run its project-details
   check and rewrite or drop anything that fails.
5. Resolve the repository and deliver the report as the procedure describes for the mode.
6. End with what happened to the report: the issue or comment link, the browser link, or the
   local file path.

This skill writes only `<artifacts_dir>/plugin-feedback.md`, and posts to the plugin's repository
only on the user's explicit approval of the exact text and destination. It never changes the
plugin's own files.
