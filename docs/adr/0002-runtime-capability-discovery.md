# 0002. Discover tools at runtime through an open, data-driven capability taxonomy

- Status: Accepted
- Date: 2026-12-03

## Context

Users work with very different toolchains: different issue trackers, document stores, chat
systems, source hosts, CI systems, clouds, cluster managers, databases, observability platforms,
analytics, and business systems, or none of them. An agent that names a specific product in its
instructions works for some users and fails for everyone else. The agents must work anywhere and
still make good use of whatever a user has, including tools nobody anticipated.

Three requirements follow:

1. **Breadth**: the vocabulary must cover the whole lifecycle, from discovery and product work
   through delivery, cloud operations, security, and go-to-market, not only engineering.
2. **Openness**: a tool that fits no known category must still be usable, without a code change.
3. **Safety**: many tools reach production systems (clouds, clusters, databases, secrets,
   payments). Discovery must never act, and later use must respect environment and access level.

No existing taxonomy fits all three. The CNCF landscape covers cloud-native infrastructure only.
DevOps toolchain models (plan, code, build, test, release, deploy, operate, monitor) cover
engineering delivery but not product, design, business, or research tools. The official MCP
registry has no category field. A survey of 316 published Claude Code integrations, grouped by
their declared marketplace categories, shows the real spread: development, productivity,
databases, monitoring, security, design, deployment, automation, testing, and more.

## Decision

### A two-level taxonomy, stored as data

Capabilities are grouped into **domains** and defined in one data file,
`plugins/sdlc/references/capabilities/registry.json`. Each capability declares:

| Field | Meaning |
|---|---|
| `id` | stable snake_case identifier that agents refer to, for example `cloud_provider` |
| `domain` | one of the domains below |
| `purpose` | what agents use it for |
| `signals` | words in a tool's name or description that suggest this capability |
| `examples` | well-known products, for classification only; agents never depend on them |
| `phases` | lifecycle phases that typically use it |
| `sensitive` | `true` when the capability can reach production systems, money, identity, or secrets |

Domains: work management, communication, product and design, source and delivery,
infrastructure and cloud, data, operations and reliability, security and compliance, business
operations, research and knowledge.

Agent instructions name capability ids, never products. Adding or refining a capability is a data
change validated by CI, not an edit to every agent (open for extension, closed for modification).

### Open-world discovery

Discovery (`references/process/capability-discovery.md`, exposed as `/sdlc:setup`):

1. **Detects** candidates: tools from connected MCP servers, command-line tools on the path, and
   repository signals (remote URL, CI, infrastructure-as-code, and container configuration).
2. **Classifies** each candidate against the registry by its signals. One tool may serve several
   capabilities; one capability may have several tools (for example two clouds).
3. **Proposes new capabilities** for tools that match nothing: an `x_<slug>` id, a domain, and a
   one-line purpose, confirmed with the user and recorded in the project. Recurring custom
   capabilities are candidates for the shared registry.
4. **Confirms** the mapping with the user and offers to help connect missing capabilities.
5. **Records** bindings in the project's `.sdlc/config.yaml` so the user is asked once.
6. **Falls back** to local files and manual steps for any capability with no tool.

### Safety

- Discovery probes are read-only: listing, describing, and identity checks. Discovery never
  writes, sends, creates, or changes anything.
- Each binding records the **environments** it can reach and its **access level**. Bindings to
  `sensitive` capabilities default to read-only.
- Any write through a `sensitive` capability needs explicit approval of that specific action,
  naming the target environment. Production is never touched by default.
- Secret values are never read into the conversation, printed, or written to any file.
- Nothing is ever sent outside the user's machine (published, posted, created) without explicit
  approval for that specific action.

## Alternatives considered

- **A short fixed list of categories in prose.** This record's first draft. Rejected: it covered
  only the first phases' needs, silently hid every other tool, and needed agent edits to extend.
- **Adopt an external taxonomy.** Rejected: each candidate covers one slice of the lifecycle (see
  Context), and none carries the safety attributes agents need.
- **Free-form tags with no shared vocabulary.** Rejected: agents could not state what they need,
  and the same tool would be described differently in every project.
- **Hardcode products with conditionals.** Rejected: an ever-growing list, still wrong for the
  unlisted majority, and it leaks vendor assumptions into every agent.
- **Ask every time.** Rejected: repetitive; the cached, confirmed mapping is re-validated only
  when a recorded tool is no longer available.

## Consequences

- Agents degrade gracefully: with no integrations at all, every phase still works locally.
- Phase skills declare the capabilities they need as required or optional, so discovery runs only
  for what is needed.
- The registry is a shared vocabulary that evolves by pull request, with CI checking its structure.
- `.sdlc/config.yaml` is per project and may be committed so a team shares one mapping. It never
  contains credentials; it stores tool identifiers, environments, access levels, and choices.
- Product names appear only as classification examples, never as instructions.

## References

- CNCF Cloud Native Landscape: <https://github.com/cncf/landscape>
- DevOps toolchain: <https://en.wikipedia.org/wiki/DevOps_toolchain>
- MCP Registry: <https://modelcontextprotocol.io/registry/about>
