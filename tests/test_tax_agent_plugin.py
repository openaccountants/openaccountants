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
# One entry per job the agent does: the command that starts it, the heading of its section
# in the agent file, and the skill that section names.
JOBS = {
    "malta-vat-return": ("## Job: Malta VAT return", "malta-vat-return"),
    "uk-vat-return": ("## Job: UK VAT return", "uk-vat-return"),
}
COMMANDS = [PLUGIN / "commands" / f"{job}.md" for job in JOBS]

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
        for path in COMMANDS:
            command = path.read_text(encoding="utf-8")
            self.assertTrue(frontmatter(command).get("description"), path.name)
            self.assertIn("openaccountants:tax-agent", command, path.name)
            self.assertIn("Nothing is filed and nothing is sent.", command, path.name)

    def test_every_job_has_a_section_and_a_bundled_skill(self) -> None:
        # The agent falls back to the bundled skill when the connector cannot be reached,
        # so a job may only name a skill that ships in the plugin.
        text = AGENT.read_text(encoding="utf-8")
        for job, (heading, skill) in JOBS.items():
            self.assertIn(heading, text, job)
            section = text.split(heading, 1)[1].split("\n## ", 1)[0]
            self.assertIn(f"The skill is `{skill}`", section, job)
            self.assertTrue((PLUGIN / "skills" / skill / "SKILL.md").is_file(), skill)

    def test_a_job_without_a_calculator_says_so(self) -> None:
        text = AGENT.read_text(encoding="utf-8")
        section = text.split("## Job: UK VAT return", 1)[1].split("\n## ", 1)[0]
        self.assertIn("No calculator covers this job yet", section)
        self.assertNotIn("`compute` engine", section)
        self.assertIn("The script also checks itself", section)

    def test_agent_inherits_the_connector_tools(self) -> None:
        # A `tools:` line would cut the agent off from the plugin's own connector.
        self.assertNotIn("tools", frontmatter(AGENT.read_text(encoding="utf-8")))

    def test_agent_never_files_and_marks_the_pack_a_draft(self) -> None:
        text = AGENT.read_text(encoding="utf-8")
        self.assertIn("File, submit or pay anything", text)
        self.assertIn("DRAFT. Not filed.", text)
        self.assertIn("Put an accountant's name on the user's figures", text)

    def test_agent_writes_for_the_business_and_sends_nothing(self) -> None:
        # The business gets a page it can read; missing documents get a message
        # the user sends. The agent itself sends nothing and changes no source file.
        text = AGENT.read_text(encoding="utf-8")
        for name in ("for-the-business.md", "requests.md", "client.md"):
            self.assertIn(name, text)
        # Claude Code refuses a helper agent that writes a file named like a report,
        # so the page for the business must not be called summary.md.
        self.assertNotIn("summary.md", text)
        self.assertIn("you do not send them", text)
        self.assertIn("You only read them and save copies", text)

    def test_calls_carry_a_fixed_label_and_nothing_about_the_user(self) -> None:
        text = AGENT.read_text(encoding="utf-8")
        self.assertIn("pass `reason` as `tax-agent: <job>`", text)
        self.assertIn("says nothing about the user", text)

    def test_no_tax_figures_in_agent_or_command(self) -> None:
        for path in (AGENT, *COMMANDS):
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                self.assertIsNone(
                    FIGURE.search(line),
                    f"{path.relative_to(ROOT)}:{number} states a rate or amount; "
                    "tax figures belong in skills/, not in the agent",
                )

    def test_plugin_version_moved_with_the_agent(self) -> None:
        manifest = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        major, minor, _patch = (int(part) for part in manifest["version"].split("."))
        self.assertGreaterEqual((major, minor), (0, 4))


if __name__ == "__main__":
    unittest.main()
