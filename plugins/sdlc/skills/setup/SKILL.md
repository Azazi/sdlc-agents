---
name: setup
description: Discover which tools this environment provides (issue tracker, document store, chat, source host, CI, observability, web research), confirm them with the user, and record the mapping in .sdlc/config.yaml so every sdlc agent can use them.
argument-hint: "[--reset]"
disable-model-invocation: true
---

# sdlc setup

Map this environment's tools to the capability categories every sdlc agent relies on.

1. Read `${CLAUDE_PLUGIN_ROOT}/references/process/capability-discovery.md` and follow its
   procedure for **all** categories. If that path does not resolve, find the file with a search
   for `references/process/capability-discovery.md` under the installed plugin.
2. With `--reset`, ignore any existing `.sdlc/config.yaml` and rediscover everything; show the
   old and new mapping side by side before overwriting.
3. Also confirm the artifact locations (`artifacts_dir`, `adr_dir`) and the default publish
   destination.
4. Finish with the recorded mapping, the categories that will fall back to local behavior, and
   the suggested first command: `/sdlc:discover <idea>` for a new idea, or the phase that matches
   the user's existing material.

This skill only reads and probes. The single file it writes is `.sdlc/config.yaml`, after the
user confirms (or, in a headless run, after recording each choice as an assumption).
