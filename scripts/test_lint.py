"""Behavior tests for scripts/lint.py. Run: python3 -m unittest discover -s scripts"""
from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

import lint

VALID_SKILL = "---\nname: prd\ndescription: Draft a PRD.\n---\nBody.\n"
VALID_AGENT = "---\nname: prd-critic\ndescription: Critique a PRD.\nmodel: inherit\ncolor: blue\n---\nBody.\n"


class RepoFixture:
    """A throwaway git repository holding a minimal valid marketplace and plugin."""

    def __init__(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.write(".claude-plugin/marketplace.json", json.dumps(
            {"name": "m", "owner": {"name": "o"}, "plugins": [{"name": "sdlc", "source": "./plugins/sdlc"}]}))
        self.write("plugins/sdlc/.claude-plugin/plugin.json", json.dumps({"name": "sdlc", "version": "0.1.0"}))

    def write(self, relative: str, content: str) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def messages(self) -> list[str]:
        return [finding.message for finding in lint.lint(self.root)]

    def close(self) -> None:
        self._tmp.cleanup()


class LintTest(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = RepoFixture()

    def tearDown(self) -> None:
        self.repo.close()

    def test_given_valid_plugin_when_linted_then_no_findings(self) -> None:
        self.repo.write("plugins/sdlc/skills/prd/SKILL.md", VALID_SKILL)
        self.repo.write("plugins/sdlc/agents/prd-critic.md", VALID_AGENT)

        messages = self.repo.messages()

        self.assertEqual(messages, [])

    def test_given_em_dash_in_markdown_when_linted_then_reported(self) -> None:
        self.repo.write("README.md", f"Fast {lint.EM_DASH} and wrong.\n")

        messages = self.repo.messages()

        self.assertTrue(any("em-dash" in m for m in messages))

    def test_given_skill_name_differs_from_directory_when_linted_then_reported(self) -> None:
        self.repo.write("plugins/sdlc/skills/prd/SKILL.md", VALID_SKILL.replace("name: prd", "name: other"))

        messages = self.repo.messages()

        self.assertTrue(any("must equal directory name 'prd'" in m for m in messages))

    def test_given_skill_with_folded_description_when_linted_then_accepted(self) -> None:
        folded = "---\nname: prd\ndescription: >\n  Draft a PRD\n  from a brief.\n---\n"
        self.repo.write("plugins/sdlc/skills/prd/SKILL.md", folded)

        messages = self.repo.messages()

        self.assertEqual(messages, [])

    def test_given_agent_missing_model_when_linted_then_reported(self) -> None:
        self.repo.write("plugins/sdlc/agents/prd-critic.md", VALID_AGENT.replace("model: inherit\n", ""))

        messages = self.repo.messages()

        self.assertIn("frontmatter 'model' is required", messages)

    def test_given_plugin_root_reference_to_missing_file_when_linted_then_reported(self) -> None:
        body = VALID_SKILL + "Read ${CLAUDE_PLUGIN_ROOT}/references/missing.md first.\n"
        self.repo.write("plugins/sdlc/skills/prd/SKILL.md", body)

        messages = self.repo.messages()

        self.assertIn("${CLAUDE_PLUGIN_ROOT}/references/missing.md does not exist", messages)

    def test_given_plugin_root_reference_to_existing_file_when_linted_then_accepted(self) -> None:
        self.repo.write("plugins/sdlc/references/intake.md", "Intake.\n")
        body = VALID_SKILL + "Read ${CLAUDE_PLUGIN_ROOT}/references/intake.md first.\n"
        self.repo.write("plugins/sdlc/skills/prd/SKILL.md", body)

        messages = self.repo.messages()

        self.assertEqual(messages, [])

    def test_given_broken_relative_link_when_linted_then_reported(self) -> None:
        self.repo.write("docs/index.md", "See [the ADR](adr/0001-missing.md).\n")

        messages = self.repo.messages()

        self.assertIn("broken relative link 'adr/0001-missing.md'", messages)

    def test_given_links_inside_code_block_or_placeholders_when_linted_then_ignored(self) -> None:
        self.repo.write("docs/index.md", "```\n[x](nowhere.md)\n```\n[y](<owner>/repo) [z](https://example.com)\n")

        messages = self.repo.messages()

        self.assertEqual(messages, [])

    def test_given_marketplace_name_mismatch_when_linted_then_reported(self) -> None:
        self.repo.write("plugins/sdlc/.claude-plugin/plugin.json", json.dumps({"name": "renamed"}))

        messages = self.repo.messages()

        self.assertTrue(any("does not match plugin.json name 'renamed'" in m for m in messages))


def registry(**overrides: object) -> str:
    capability = {"id": "cloud_provider", "domain": "infrastructure", "purpose": "Read cloud resources.",
                  "signals": ["region"], "examples": ["Example Cloud"], "phases": ["architecture"], "sensitive": True}
    capability.update(overrides)
    return json.dumps({"version": 1, "domains": [{"id": "infrastructure", "name": "Infrastructure"}],
                       "phases": ["architecture"], "capabilities": [capability]})


class CapabilityRegistryLintTest(unittest.TestCase):
    PATH = "plugins/sdlc/references/capabilities/registry.json"

    def setUp(self) -> None:
        self.repo = RepoFixture()

    def tearDown(self) -> None:
        self.repo.close()

    def test_given_valid_registry_when_linted_then_no_findings(self) -> None:
        self.repo.write(self.PATH, registry())

        messages = self.repo.messages()

        self.assertEqual(messages, [])

    def test_given_unknown_domain_when_linted_then_reported(self) -> None:
        self.repo.write(self.PATH, registry(domain="weather"))

        messages = self.repo.messages()

        self.assertIn("capability 'cloud_provider' has unknown domain 'weather'", messages)

    def test_given_custom_prefix_in_shared_registry_when_linted_then_reported(self) -> None:
        self.repo.write(self.PATH, registry(id="x_local_tool"))

        messages = self.repo.messages()

        self.assertTrue(any("must not use the custom 'x_' prefix" in m for m in messages))

    def test_given_missing_sensitivity_when_linted_then_reported(self) -> None:
        payload = json.loads(registry())
        del payload["capabilities"][0]["sensitive"]
        self.repo.write(self.PATH, json.dumps(payload))

        messages = self.repo.messages()

        self.assertIn("capability 'cloud_provider' is missing sensitive", messages)

    def test_given_duplicate_ids_when_linted_then_reported(self) -> None:
        payload = json.loads(registry())
        payload["capabilities"].append(dict(payload["capabilities"][0]))
        self.repo.write(self.PATH, json.dumps(payload))

        messages = self.repo.messages()

        self.assertIn("capability id 'cloud_provider' is duplicated", messages)

    def test_given_unknown_phase_when_linted_then_reported(self) -> None:
        self.repo.write(self.PATH, registry(phases=["astrology"]))

        messages = self.repo.messages()

        self.assertIn("capability 'cloud_provider' has unknown phases ['astrology']", messages)


if __name__ == "__main__":
    unittest.main()
