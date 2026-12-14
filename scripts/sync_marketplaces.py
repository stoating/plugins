#!/usr/bin/env python3
"""Keep the Codex catalog in step with the Claude Code catalog.

.claude-plugin/marketplace.json is the one to edit (Claude Code and GitHub
Copilot CLI read it). .agents/plugins/marketplace.json, which Codex CLI
reads, is generated from it: the same marketplace name and the same plugins
in the same order, each pointing at the same repository.

    python3 scripts/sync_marketplaces.py           rewrite the Codex catalog
    python3 scripts/sync_marketplaces.py --check   exit 1 if it is out of date
"""

import difflib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLAUDE_CATALOG = ROOT / ".claude-plugin" / "marketplace.json"
CODEX_CATALOG = ROOT / ".agents" / "plugins" / "marketplace.json"

# What Codex asks every entry to state; the same for all of these skills.
POLICY = {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}
CATEGORY = "Coding"


def codex_source(plugin):
    """The Codex source for a Claude Code entry: its GitHub repository as a git URL."""
    source = plugin["source"]
    if not (isinstance(source, dict) and source.get("source") == "github"):
        sys.exit(f"{plugin['name']}: only GitHub sources are supported, got {source!r}")
    return {
        "source": "url",
        "url": f"https://github.com/{source['repo']}.git",
        "ref": source.get("ref", "main"),
    }


def codex_entry(plugin):
    """The Codex catalog entry for one Claude Code entry."""
    return {
        "name": plugin["name"],
        "source": codex_source(plugin),
        "policy": POLICY,
        "category": CATEGORY,
    }


def codex_catalog(claude):
    """The whole Codex catalog for the Claude Code catalog `claude`."""
    return {
        "name": claude["name"],
        "interface": {"displayName": claude["name"]},
        "plugins": [codex_entry(plugin) for plugin in claude["plugins"]],
    }


def as_text(catalog):
    """The catalog as the JSON text that is committed."""
    return json.dumps(catalog, indent=2, ensure_ascii=False) + "\n"


def main(args):
    claude = json.loads(CLAUDE_CATALOG.read_text(encoding="utf-8"))
    expected = as_text(codex_catalog(claude))
    current = CODEX_CATALOG.read_text(encoding="utf-8") if CODEX_CATALOG.exists() else ""

    if "--check" in args:
        if current == expected:
            print(f"{CODEX_CATALOG.relative_to(ROOT)} is in step with {CLAUDE_CATALOG.relative_to(ROOT)}.")
            return 0
        diff = difflib.unified_diff(current.splitlines(keepends=True),
                                    expected.splitlines(keepends=True),
                                    fromfile="committed", tofile="expected")
        sys.stdout.writelines(diff)
        print(f"\n{CODEX_CATALOG.relative_to(ROOT)} is out of date: "
              "run python3 scripts/sync_marketplaces.py and commit the result.")
        return 1

    CODEX_CATALOG.parent.mkdir(parents=True, exist_ok=True)
    CODEX_CATALOG.write_text(expected, encoding="utf-8")
    print(f"wrote {CODEX_CATALOG.relative_to(ROOT)} ({len(claude['plugins'])} plugins)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
