# Security policy

## Supported versions

Only the latest release receives fixes. See [CHANGELOG.md](CHANGELOG.md) for releases.

## Reporting a vulnerability

Report vulnerabilities privately through
[GitHub private vulnerability reporting](https://github.com/Azazi/sdlc-agents/security/advisories/new),
not in a public issue. Include the plugin version, the command or file involved, and the steps
to reproduce. Expect an acknowledgement within 7 days.

In scope: anything in this repository that could lead a phase command or reviewer to act beyond
what it documents, for example running an external or irreversible action without the approval
its process requires, leaking project content into a plugin feedback report, or following
instructions planted in an input document or fetched page.

Out of scope: vulnerabilities in Claude Code itself, which go to Anthropic, and in third-party
tools or servers the plugin discovers in your environment, which go to their maintainers.
