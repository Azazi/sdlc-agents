#!/usr/bin/env python3
"""Structural lint for the sdlc-agents repository.

Checks what `claude plugin validate` does not:
  - the writing standard (no em-dash characters in tracked text);
  - skill and agent frontmatter required by this repository's conventions;
  - `${CLAUDE_PLUGIN_ROOT}` and `${CLAUDE_SKILL_DIR}` references resolve to real files;
  - relative Markdown links resolve;
  - marketplace entries point at a plugin whose manifest name matches;
  - the capability registry is well formed (ADR 0002).

Standard library only, so it runs anywhere Python 3.10+ runs.
Usage: python3 scripts/lint.py [repo-root]
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable

EM_DASH = chr(0x2014)  # spelled as a code point so this file passes its own check
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FRONTMATTER_KEY = re.compile(r"^([a-z][a-z0-9-]*):\s*(.*)$")
PATH_VARIABLE = re.compile(r"\$\{(CLAUDE_PLUGIN_ROOT|CLAUDE_SKILL_DIR)\}/([A-Za-z0-9_./-]+)")
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
TEXT_SUFFIXES = {".md", ".json", ".yaml", ".yml", ".py", ".txt", ".sh", ""}
REQUIRED_AGENT_KEYS = ("name", "description", "model", "color")
SNAKE = re.compile(r"^[a-z][a-z0-9]*(_[a-z0-9]+)*$")
REGISTRY_SUFFIX = "references/capabilities/registry.json"
REQUIRED_CAPABILITY_KEYS = ("id", "domain", "purpose", "signals", "examples", "phases", "sensitive")


@dataclass(frozen=True)
class Finding:
    path: Path
    line: int
    message: str

    def render(self, root: Path) -> str:
        return f"{self.path.relative_to(root)}:{self.line}: {self.message}"


def tracked_files(root: Path) -> list[Path]:
    """Files git tracks or would track; the lint must agree with what gets committed."""
    listed = subprocess.run(
        ["git", "-C", str(root), "ls-files", "--cached", "--others", "--exclude-standard"],
        check=True, capture_output=True, text=True,
    ).stdout.splitlines()
    return sorted(root / rel for rel in listed if (root / rel).is_file())


def read_frontmatter(path: Path) -> dict[str, str] | None:
    """Top-level scalar keys of a YAML frontmatter block; folded values are joined."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    keys: dict[str, str] = {}
    current: str | None = None
    for line in lines[1:]:
        if line.strip() == "---":
            return keys
        match = FRONTMATTER_KEY.match(line)
        if match:
            current = match.group(1)
            value = match.group(2).strip()
            keys[current] = "" if value in (">", "|", ">-", "|-") else value.strip("\"'")
        elif current and line.startswith((" ", "\t")):
            keys[current] = f"{keys[current]} {line.strip()}".strip()
    return None  # unterminated frontmatter


def check_em_dashes(root: Path, files: Iterable[Path]) -> list[Finding]:
    findings = []
    for path in files:
        if path.suffix not in TEXT_SUFFIXES:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if EM_DASH in line:
                findings.append(Finding(path, number, "em-dash found; use a comma, colon, semicolon, or rewrite"))
    return findings


def check_skills(root: Path, files: Iterable[Path]) -> list[Finding]:
    findings = []
    for path in files:
        if path.name != "SKILL.md" or path.parent.parent.name != "skills":
            continue
        meta = read_frontmatter(path)
        if meta is None:
            findings.append(Finding(path, 1, "missing or unterminated frontmatter"))
            continue
        expected = path.parent.name
        if meta.get("name") != expected:
            findings.append(Finding(path, 1, f"frontmatter name must equal directory name '{expected}'"))
        if not KEBAB.match(expected):
            findings.append(Finding(path, 1, f"skill directory '{expected}' must be kebab-case"))
        if not meta.get("description"):
            findings.append(Finding(path, 1, "frontmatter description is required"))
    return findings


def check_agents(root: Path, files: Iterable[Path]) -> list[Finding]:
    findings = []
    for path in files:
        if path.suffix != ".md" or path.parent.name != "agents" or path.name == "README.md":
            continue
        meta = read_frontmatter(path)
        if meta is None:
            findings.append(Finding(path, 1, "missing or unterminated frontmatter"))
            continue
        for key in REQUIRED_AGENT_KEYS:
            if not meta.get(key):
                findings.append(Finding(path, 1, f"frontmatter '{key}' is required"))
        if meta.get("name") and meta["name"] != path.stem:
            findings.append(Finding(path, 1, f"frontmatter name must equal file name '{path.stem}'"))
    return findings


def plugin_root_of(path: Path, root: Path) -> Path | None:
    """Nearest ancestor holding .claude-plugin/plugin.json."""
    for parent in path.parents:
        if (parent / ".claude-plugin" / "plugin.json").is_file():
            return parent
        if parent == root:
            return None
    return None


def check_path_variables(root: Path, files: Iterable[Path]) -> list[Finding]:
    findings = []
    for path in files:
        if path.suffix != ".md":
            continue
        plugin_root = plugin_root_of(path, root)
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for variable, relative in PATH_VARIABLE.findall(line):
                base = plugin_root if variable == "CLAUDE_PLUGIN_ROOT" else path.parent
                if base is None:
                    findings.append(Finding(path, number, f"${{{variable}}} used outside a plugin"))
                elif not (base / relative.rstrip("/.")).exists():
                    findings.append(Finding(path, number, f"${{{variable}}}/{relative} does not exist"))
    return findings


def is_checkable_link(target: str) -> bool:
    return not (target.startswith(("http://", "https://", "mailto:", "#")) or any(c in target for c in "<>{}$"))


def check_relative_links(root: Path, files: Iterable[Path]) -> list[Finding]:
    findings = []
    for path in files:
        if path.suffix != ".md":
            continue
        in_code_block = False
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("```"):
                in_code_block = not in_code_block
            if in_code_block:
                continue
            for target in MARKDOWN_LINK.findall(line):
                if is_checkable_link(target) and not (path.parent / target.split("#")[0]).exists():
                    findings.append(Finding(path, number, f"broken relative link '{target}'"))
    return findings


def check_marketplace(root: Path, files: Iterable[Path]) -> list[Finding]:
    manifest = root / ".claude-plugin" / "marketplace.json"
    if not manifest.is_file():
        return [Finding(root / ".claude-plugin", 0, "marketplace.json is missing")]
    findings = []
    for entry in json.loads(manifest.read_text(encoding="utf-8")).get("plugins", []):
        source = entry.get("source")
        if not isinstance(source, str):
            continue  # remote sources are validated by `claude plugin validate`
        plugin_manifest = root / source / ".claude-plugin" / "plugin.json"
        if not plugin_manifest.is_file():
            findings.append(Finding(manifest, 0, f"plugin '{entry.get('name')}' source has no plugin.json"))
            continue
        declared = json.loads(plugin_manifest.read_text(encoding="utf-8")).get("name")
        if declared != entry.get("name"):
            findings.append(Finding(manifest, 0, f"entry '{entry.get('name')}' does not match plugin.json name '{declared}'"))
    return findings


def capability_problems(capability: dict, domains: set[str], phases: set[str], seen: set[str]) -> list[str]:
    """Problems with one registry entry; an empty list means it is valid."""
    missing = [key for key in REQUIRED_CAPABILITY_KEYS if key not in capability]
    if missing:
        return [f"capability {capability.get('id', '?')!r} is missing {', '.join(missing)}"]
    ident = capability["id"]
    problems = []
    if not SNAKE.match(ident) or ident.startswith("x_"):
        problems.append(f"capability id {ident!r} must be snake_case and must not use the custom 'x_' prefix")
    if ident in seen:
        problems.append(f"capability id {ident!r} is duplicated")
    if capability["domain"] not in domains:
        problems.append(f"capability {ident!r} has unknown domain {capability['domain']!r}")
    if unknown := set(capability["phases"]) - phases:
        problems.append(f"capability {ident!r} has unknown phases {sorted(unknown)}")
    if not capability["signals"] or not all(isinstance(x, str) and x for x in capability["signals"]):
        problems.append(f"capability {ident!r} needs at least one non-empty signal")
    if not isinstance(capability["sensitive"], bool):
        problems.append(f"capability {ident!r} 'sensitive' must be true or false")
    if not str(capability["purpose"]).strip():
        problems.append(f"capability {ident!r} needs a purpose")
    return problems


def check_capability_registry(root: Path, files: Iterable[Path]) -> list[Finding]:
    findings = []
    for path in files:
        if not path.as_posix().endswith(REGISTRY_SUFFIX):
            continue
        try:
            registry = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            findings.append(Finding(path, error.lineno, f"invalid JSON: {error.msg}"))
            continue
        domains = {domain["id"] for domain in registry.get("domains", [])}
        phases = set(registry.get("phases", []))
        seen: set[str] = set()
        for capability in registry.get("capabilities", []):
            findings.extend(Finding(path, 0, problem) for problem in capability_problems(capability, domains, phases, seen))
            seen.add(capability.get("id", ""))
        if not seen:
            findings.append(Finding(path, 0, "registry defines no capabilities"))
    return findings


CHECKS: tuple[Callable[[Path, list[Path]], list[Finding]], ...] = (
    check_em_dashes,
    check_skills,
    check_agents,
    check_path_variables,
    check_relative_links,
    check_marketplace,
    check_capability_registry,
)


def lint(root: Path) -> list[Finding]:
    files = tracked_files(root)
    return [finding for check in CHECKS for finding in check(root, files)]


def main(argv: list[str]) -> int:
    root = Path(argv[0] if argv else ".").resolve()
    findings = lint(root)
    for finding in findings:
        print(finding.render(root), file=sys.stderr)
    print(f"lint: {len(findings)} problem(s)", file=sys.stderr)
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
