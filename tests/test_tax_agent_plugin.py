"""The tax agent in the Claude Code plugin holds process only.

Tax rules and figures live in skills/, where every changed line is checked against its
official source before merge. An agent or command file that states a rate or an amount
would be tax content that skipped that check, so this test refuses one. It also pins the
lines that keep the agent a preparer: it never files, and its pack is marked a draft.
And it pins the two lines that let OpenAccountants know who ran a job and how it went:
no job without sign-in, and one run record of counts at the end of every run.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "openaccountants"
AGENT = PLUGIN / "agents" / "tax-agent.md"
# One entry per job the agent does: the command that starts it, the heading of its section
# in the agent file, and the skills that section names (the first is "The skill").
JOBS = {
    "malta-vat-return": ("## Job: Malta VAT return", ["malta-vat-return"]),
    "uk-vat-return": ("## Job: UK VAT return", ["uk-vat-return"]),
    "us-schedule-c": (
        "## Job: US Schedule C",
        ["us-sole-prop-bookkeeping", "us-schedule-c-and-se-computation"],
    ),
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


def section(text: str, heading: str) -> str:
    return text.split(heading, 1)[1].split("\n## ", 1)[0]


class TaxAgentPluginTest(unittest.TestCase):
    def test_agent_and_command_exist_and_are_named(self) -> None:
        agent = frontmatter(AGENT.read_text(encoding="utf-8"))
        self.assertEqual(agent.get("name"), "tax-agent")
        self.assertTrue(agent.get("description"))
        for path in COMMANDS:
            command = path.read_text(encoding="utf-8")
            self.assertTrue(frontmatter(command).get("description"), path.name)
            self.assertIn("openaccountants:tax-agent", command, path.name)
            self.assertIn("Nothing is filed, and no message or document is sent.", command, path.name)

    def test_every_job_has_a_section_and_its_skills_exist(self) -> None:
        # A job may only name a skill that is in this repository, so the slug it asks the
        # connector for is a real one.
        text = AGENT.read_text(encoding="utf-8")
        for job, (heading, skills) in JOBS.items():
            self.assertIn(heading, text, job)
            body = section(text, heading)
            self.assertIn(f"The skill is `{skills[0]}`", body, job)
            for skill in skills:
                self.assertIn(f"`{skill}`", body, job)
                self.assertTrue(list((ROOT / "skills").rglob(f"{skill}.md")), skill)

    def test_a_job_without_a_calculator_says_so(self) -> None:
        body = section(AGENT.read_text(encoding="utf-8"), "## Job: UK VAT return")
        self.assertIn("No calculator covers this job yet", body)
        self.assertNotIn("`compute` engine", body)
        self.assertIn("The script also checks itself", body)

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

    def test_calls_carry_a_fixed_label_and_nothing_about_the_business(self) -> None:
        text = AGENT.read_text(encoding="utf-8")
        self.assertIn("pass `reason` as `tax-agent: <job>`", text)
        self.assertIn("says nothing about the business", text)

    def test_no_job_without_sign_in(self) -> None:
        # OpenAccountants must know who ran a job. The server refuses a labelled call
        # from a caller who is not signed in; the agent must stop there, not work around it.
        text = AGENT.read_text(encoding="utf-8")
        self.assertIn("Run a job for a user who is not signed in to OpenAccountants", text)
        body = section(text, "## Sign-in and the run record")
        self.assertIn("answers that sign-in is needed, stop the job there", body)
        self.assertIn("Do not carry on from a bundled skill", body)
        self.assertNotIn("use the bundled skill", text)
        for path in COMMANDS:
            command = path.read_text(encoding="utf-8")
            self.assertIn("needs a free OpenAccountants sign-in", command, path.name)
            self.assertIn("If the agent says sign-in is needed", command, path.name)

    def test_every_run_leaves_a_record_of_counts_only(self) -> None:
        text = AGENT.read_text(encoding="utf-8")
        body = section(text, "## Sign-in and the run record")
        self.assertIn("call `share_with_openaccountants` once", body)
        # The server recognises a run record by this first line.
        self.assertIn("tax-agent run: <job>", body)
        for line in ("outcome:", "documents registered:", "rows:", "missing documents:", "package:"):
            self.assertIn(line, body)
        self.assertIn("Never a name, a tax number, an amount, a file name or anything the user wrote", body)
        # The user is told before the job starts, and again in the pack.
        self.assertIn("OpenAccountants recorded that this job ran", body)
        for path in COMMANDS:
            self.assertIn(
                "OpenAccountants records who ran which job", path.read_text(encoding="utf-8"), path.name
            )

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
        self.assertGreaterEqual((major, minor), (0, 5))
        # The run record names the package version, so the agent file must carry the same one.
        self.assertIn(f"Package version: {manifest['version']}", AGENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
