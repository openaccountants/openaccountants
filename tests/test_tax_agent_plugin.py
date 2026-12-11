"""The tax agent in the Claude Code plugin holds process only.

Tax rules and figures live in skills/, where every changed line is checked against its
official source before merge. An agent or command file that states a rate or an amount
would be tax content that skipped that check, so this test refuses one. It also pins the
lines that keep the agent a preparer: it never files, and its pack is marked a draft.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "openaccountants"
AGENT = PLUGIN / "agents" / "tax-agent.md"
COMMAND = PLUGIN / "commands" / "malta-vat-return.md"

# A percentage, or a money amount with a currency sign or code next to it.
FIGURE = re.compile(r"\d\s?%|[€$£]\s?\d|\b(?:EUR|USD|GBP)\s?\d|\d\s?(?:EUR|USD|GBP)\b")


def frontmatter(text: str) -> dict:
    assert text.startswith("---\n"), "file must start with frontmatter"
    block = text.split("---\n", 2)[1]
    out = {}
    for line in block.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            out[key.strip()] = value.strip()
    return out


class TaxAgentPluginTest(unittest.TestCase):
    def test_agent_and_command_exist_and_are_named(self) -> None:
        agent = frontmatter(AGENT.read_text(encoding="utf-8"))
        self.assertEqual(agent.get("name"), "tax-agent")
        self.assertTrue(agent.get("description"))
        command = COMMAND.read_text(encoding="utf-8")
        self.assertTrue(frontmatter(command).get("description"))
        self.assertIn("openaccountants:tax-agent", command)

    def test_agent_inherits_the_connector_tools(self) -> None:
        # A `tools:` line would cut the agent off from the plugin's own connector.
        self.assertNotIn("tools", frontmatter(AGENT.read_text(encoding="utf-8")))

    def test_agent_never_files_and_marks_the_pack_a_draft(self) -> None:
        text = AGENT.read_text(encoding="utf-8")
        self.assertIn("File, submit or pay anything", text)
        self.assertIn("DRAFT. Not filed.", text)
        self.assertIn("Put an accountant's name on the user's figures", text)

    def test_no_tax_figures_in_agent_or_command(self) -> None:
        for path in (AGENT, COMMAND):
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                self.assertIsNone(
                    FIGURE.search(line),
                    f"{path.relative_to(ROOT)}:{number} states a rate or amount; "
                    "tax figures belong in skills/, not in the agent",
                )

    def test_plugin_version_moved_with_the_agent(self) -> None:
        manifest = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        major, minor, _patch = (int(part) for part in manifest["version"].split("."))
        self.assertGreaterEqual((major, minor), (0, 3))


if __name__ == "__main__":
    unittest.main()
