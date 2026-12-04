# 0002. Discover tools at runtime through capability categories

- Status: Accepted
- Date: 2026-12-03

## Context

Users work with very different toolchains: different issue trackers, document stores, chat
systems, source hosts, CI systems, and observability platforms, or none of them. An agent that
names a specific product in its instructions works for some users and fails for everyone else.
The agents must work anywhere and still make good use of whatever a user does have.

## Decision

Agent instructions refer only to **capability categories**, never to products:

| Category | Used for |
|---|---|
| `issue_tracker` | Reading tickets, creating work items from a plan |
| `doc_store` | Publishing approved artifacts for others to read and comment on |
| `chat` | Sending an escalation note or a summary, only with explicit approval |
| `vcs_host` | Branches, pull requests, review comments |
| `ci` | Watching checks on a pull request |
| `observability` | Reading service-level objectives, alerts, and dashboards |
| `web_research` | Searching and reading public sources |

A shared discovery step (`references/process/capability-discovery.md`, exposed to users as
`/sdlc:setup`) runs before a phase needs a capability:

1. **Detect** candidates: tools exposed by connected MCP servers, command-line tools on the path,
   and signals in the repository (remote URL, CI configuration files).
2. **Classify** each candidate into a category.
3. **Confirm** the mapping with the user; offer to help connect a missing capability.
4. **Record** the confirmed mapping in the project's `.sdlc/config.yaml` so the user is asked once.
5. **Fall back** to local files and manual steps for any category with no tool.

Nothing is ever sent outside the user's machine (published, posted, created) without explicit
approval for that specific action.

## Alternatives considered

- **Hardcode common products with conditionals.** Rejected: an ever-growing list, still wrong for
  the unlisted majority, and it leaks vendor assumptions into every agent.
- **Require users to configure everything up front.** Rejected: friction before any value, and
  configuration drifts from what is actually installed.
- **Ask every time.** Rejected: repetitive; the cached, confirmed mapping is re-validated only
  when a recorded tool is no longer available.

## Consequences

- Agents degrade gracefully: with no integrations at all, every phase still works locally.
- `.sdlc/config.yaml` is per project and may be committed so a team shares one mapping. It must
  never contain credentials; it stores only tool identifiers and destination choices.
- Product names may appear in documentation only as examples of a category.
