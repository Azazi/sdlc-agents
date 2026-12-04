# Capability discovery

How an agent finds out which tools the user's environment provides, without assuming any vendor.
The rationale is in the repository's ADR 0002.

## Categories

| Category | Used for | Typical signals in a tool's name or description |
|---|---|---|
| `issue_tracker` | read tickets; create work items from a plan | issue, ticket, story, epic, backlog, sprint |
| `doc_store` | publish approved artifacts for comment | page, document, doc, wiki, space, drive, file |
| `chat` | send an escalation note or summary | message, channel, thread, conversation, post |
| `vcs_host` | branches, pull requests, review comments | pull request, merge request, repository, review |
| `ci` | watch checks on a pull request | workflow, pipeline, run, job, check, build |
| `observability` | read service objectives, alerts, dashboards | metric, monitor, alert, SLO, trace, log, incident |
| `web_research` | search and read public sources | search, fetch, browse, web |

## Procedure

Run only for the categories the current phase needs. `/sdlc:setup` runs it for all of them.

1. **Read the cache.** If `.sdlc/config.yaml` exists and records a tool for the category, check
   that the tool is still available in this session. If it is, use it and stop. If not, say so
   and continue with step 2 for that category.
2. **Detect candidates.**
   - Tools exposed in this session by connected MCP servers: classify each by its name and
     description using the signals above. A server whose tools span several categories may serve
     several.
   - Command-line tools: identify the repository host from `git remote get-url origin` and check
     whether that host's CLI is installed and authenticated (for example `gh` for GitHub or
     `glab` for GitLab). Detect CI from configuration files in the repository (for example
     `.github/workflows/`, `.gitlab-ci.yml`, `Jenkinsfile`, `.circleci/`, `azure-pipelines.yml`).
   - Read-only probes only. Never call a tool that writes, sends, or creates during discovery.
3. **Confirm with the user** (interactive): show one table of category, chosen tool, and how it
   was detected, plus categories with no tool. Ask the user to confirm, correct, or name a tool
   that was missed. For a missing category the user wants, explain how to connect one (an MCP
   server or a CLI) and continue without it.
   In autonomous mode, use detected tools without confirmation and record each as an assumption.
4. **Record** the confirmed mapping in `.sdlc/config.yaml` (create `.sdlc/` if needed). Ask
   whether the file should be committed so the team shares it.
5. **Fall back** for every category without a tool: local files for `doc_store`, a written note
   for `chat`, local checks for `ci`, and a list of manual steps for the rest.

## `.sdlc/config.yaml`

```yaml
version: 1
artifacts_dir: docs/sdlc        # where phase artifacts are saved
adr_dir: docs/adr               # where ADRs are saved
capabilities:                   # null when no tool is available
  issue_tracker:
    tool: <mcp server name or CLI>
    detected_by: <mcp | cli | config-file | user>
    confirmed_at: <YYYY-MM-DD>
  doc_store: null
  chat: null
  vcs_host: null
  ci: null
  observability: null
  web_research: null
publish:
  default_destination: local    # local | doc_store | issue_tracker
```

Never write credentials, tokens, account identifiers, or URLs containing secrets to this file.
It records only which tool serves each category and the user's choices.
