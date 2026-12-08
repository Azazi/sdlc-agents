# Capability discovery

How an agent finds out which tools the user's environment provides, without assuming any vendor,
and without acting on anything while it looks. The rationale is in the repository's ADR 0002.

## The registry

[../capabilities/registry.json](../capabilities/registry.json) defines every known capability:
its `id`, `domain`, `purpose`, classification `signals`, product `examples`, the `phases` that use
it, and whether it is `sensitive` (can reach production systems, money, identity, or secrets).

Agents refer to capabilities only by `id`. Product names in `examples` exist to help
classification; never assume a user has any of them.

## Procedure

A phase runs discovery only for the capabilities it declares. `/sdlc:setup` runs it for all.

1. **Read the cache.** If `.sdlc/config.yaml` has bindings for the capability, check that each
   bound tool is still available in this session. Use the available ones; for any that are gone,
   say so and rediscover that capability.
2. **Detect candidates.** All probes are read-only.
   - **MCP tools** available in this session, by server name, tool name, and description.
   - **Command-line tools** on the path that the repository or user context points to: the
     repository host's CLI (from `git remote get-url origin`), cloud and cluster CLIs, and
     infrastructure-as-code tools. Check authentication with an identity or listing command only
     (for example a "who am I" or "list contexts" call), never a command that changes state.
   - **Repository signals**: CI configuration (for example `.github/workflows/`, `.gitlab-ci.yml`,
     `Jenkinsfile`), infrastructure-as-code files (for example `*.tf`, `Pulumi.yaml`), container
     and cluster files (for example `Dockerfile`, `Chart.yaml`, `kustomization.yaml`), and
     dependency manifests that name platforms (for example an SDK for a payments or analytics
     product).
3. **Classify.** Match each candidate's name and description against every capability's
   `signals` and `examples`, by meaning rather than exact words. A tool may serve several
   capabilities; a capability may have several tools.
4. **Propose new capabilities** for candidates that match nothing but look useful for the
   lifecycle: an id `x_<snake_case_name>`, the closest domain, a one-line purpose, and whether it
   is sensitive (when unsure, it is). Do not propose capabilities for tools with no lifecycle use.
5. **Determine reach and access** for each binding to a `sensitive` capability: which
   environments it reaches (for example the account, project, cluster context, or workspace name,
   classified as `production`, `staging`, `development`, or `unknown`) and whether its credentials
   permit writes. Treat `unknown` environments as production.
6. **Confirm with the user** (interactive): one table of capability, tool, detected by,
   environments, and access, followed by proposed custom capabilities and capabilities with no
   tool. The user confirms, corrects, adds missed tools, or excludes tools. For a missing
   capability the user wants, explain how to connect one (an MCP server or a CLI) and continue
   without it. In autonomous mode, use detected bindings read-only and record each as an assumption.
7. **Record** the confirmed result in `.sdlc/config.yaml` and ask whether to commit it so the team
   shares it.
8. **Fall back** for every capability without a tool: local files for `doc_store`, a written note
   for `chat`, local checks for `ci`, and a list of manual steps for the rest.

## Using a sensitive capability

- Bindings to sensitive capabilities start read-only, whatever the credentials allow.
- Before any write, show the exact action, the tool, and the target environment, and get explicit
  approval for that action. Approval does not carry over to the next action.
- Never write to an environment classified `production` or `unknown` unless the user names that
  environment in the approval.
- Never read, print, or store secret values; checking that a secret exists is enough.

## `.sdlc/config.yaml`

```yaml
version: 1
artifacts_dir: docs/sdlc          # where phase artifacts are saved
adr_dir: docs/adr                 # where ADRs are saved
capabilities:                     # registry id -> list of bindings; [] when none
  cloud_provider:
    - tool: <MCP server name or CLI>
      detected_by: mcp | cli | repository | user
      environments:
        - name: <account, project, or context name>
          class: production | staging | development | unknown
      access: read | write        # what the agent may do, not what credentials allow
      confirmed_at: <YYYY-MM-DD>
  doc_store: []
custom_capabilities:              # project-specific capabilities from step 4
  x_example_capability:
    domain: <registry domain id>
    purpose: <one line>
    sensitive: true
    bindings: []                  # same shape as above
excluded_tools: []                # tools the user chose not to let agents use
publish:
  default_destination: local      # local | doc_store | issue_tracker
plugin_feedback:
  offer: true                     # false stops agents offering plugin feedback at the end of a run
  repository: null                # where reports go; null uses the plugin's marketplace source
```

Never write credentials, tokens, secret values, or URLs containing secrets to this file. It
records which tools serve which capabilities, where they reach, and the user's choices.
