"""Public entry points keep MCP retrieval usable on both hosted start shapes."""

import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


class McpInstructionTests(unittest.TestCase):
    def test_public_instructions_recommend_mcp_before_alternative_access(self):
        text = (ROOT / "llms.txt").read_text()
        self.assertLess(text.index("## Recommended route for AI agents: MCP"),
                        text.index("## Alternative access when MCP is unavailable"))
        self.assertNotIn("Bundle API (recommended)", text)
        self.assertIn("menu", text)
        self.assertIn("skills_to_load", text)
        self.assertIn("Fetch additional skills and deferred sections", text)

    def test_plugin_command_handles_a_menu_without_a_preselected_slug(self):
        text = (ROOT / "plugins/openaccountants/commands/openaccountants.md").read_text()
        self.assertIn("When `start` returns `menu`", text)
        self.assertIn("An empty `skills_to_load` does not mean missing coverage", text)
        # Neither is on the hosted tool list since 3 Dec 2026; the command must not send agents to them.
        self.assertNotIn("`search_skills`", text)
        self.assertNotIn("`search_rules`", text)
        self.assertNotIn("start_help", text)

    def test_expanded_index_inherits_the_current_source_instructions(self):
        spec = importlib.util.spec_from_file_location("llms_builder", ROOT / "scripts/build-llms-full.py")
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        source = (ROOT / "llms.txt").read_text()
        with patch.object(builder, "read_text", side_effect=lambda path: source if path == "llms.txt" else "fixture"), \
                patch.object(builder, "guide_inventory", return_value="fixture inventory"):
            expanded = builder.build_text()
        self.assertTrue(expanded.startswith(source.rstrip("\n") + builder.DIVIDER))
        self.assertNotIn("Bundle API (recommended)", expanded)


if __name__ == "__main__":
    unittest.main()
