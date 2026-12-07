"""A source hold must survive old packages, aliases and cached catalogues."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from openaccountants_mcp import server
from openaccountants_mcp.eligibility import publication_holds


def document(name, status="", dependencies=()):
    dep = "depends_on:\n" + "".join(f"  - {d}\n" for d in dependencies) if dependencies else ""
    hold = f"status: {status}\n" if status else ""
    return f"---\nname: {name}\njurisdiction: XX\n{hold}{dep}---\n\n# {name}\n\nRule body.\n"


class PublicationHoldTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.patch = patch.object(server, "PACKAGES_DIR", self.root)
        self.patch.start()
        server._index.cache_clear()
        self.addCleanup(self.temp.cleanup)
        self.addCleanup(self.patch.stop)
        self.addCleanup(server._index.cache_clear)

    def write(self, name, status="", dependencies=(), folder="xx"):
        path = self.root / folder / f"{name}.md"
        path.parent.mkdir(exist_ok=True)
        path.write_text(document(name, status, dependencies))
        return path

    def test_held_file_cannot_list_load_search_or_return_sections(self):
        self.write("held", "needs_sources")
        self.write("safe")
        self.assertEqual([r["slug"] for r in server.list_skills()["skills"]], ["safe"])
        self.assertEqual([r["slug"] for r in server.search_skills("Rule")["results"]], ["safe"])
        for read in (server.get_skill, server.get_skill_sections):
            with self.assertRaisesRegex(server.ToolInputError, "held from publication"):
                read("held")
        self.assertIn("Rule body", server.get_skill("safe")["markdown"])

    def test_transitive_required_companion_is_held_without_replacement(self):
        self.write("held", "needs_sources")
        self.write("child", dependencies=["held"])
        self.write("grandchild", dependencies=["child"])
        self.write("safe")
        self.assertEqual(set(server._index()), {"safe"})
        for name in ("child", "grandchild"):
            with self.assertRaisesRegex(server.ToolInputError, "required companion unavailable"):
                server.get_skill(name)

    def test_new_hold_after_cache_removes_parent_from_list_and_blocks_read(self):
        path = self.write("parent")
        self.write("child", dependencies=["parent"])
        self.assertIn("child", server._index())
        path.write_text(document("parent", "needs_sources"))
        self.assertEqual(server.list_skills()["total"], 0)
        with self.assertRaisesRegex(server.ToolInputError, "required companion.*unavailable"):
            server.get_skill("child")
        with self.assertRaisesRegex(server.ToolInputError, "held from publication"):
            server.get_skill("parent")

    def test_identical_active_alias_cannot_erase_held_copy(self):
        self.write("alias", folder="aa")
        self.write("alias", "needs_sources", folder="zz")
        self.assertNotIn("alias", server._index())
        with self.assertRaisesRegex(server.ToolInputError, "needs_sources"):
            server.get_skill("alias")

    def test_hold_added_to_unselected_alias_after_cache_still_blocks(self):
        self.write("alias", folder="aa")
        path = self.write("alias", folder="zz")
        self.assertIn("alias", server._index())
        path.write_text(document("alias", "needs_sources"))
        self.assertNotIn("alias", server._index())
        with self.assertRaisesRegex(server.ToolInputError, "needs_sources"):
            server.get_skill("alias")

    def test_standards_are_not_held_for_non_tax_dates_or_missing_approval(self):
        self.write("ifrs-standard")
        self.assertEqual(publication_holds({"ifrs-standard": {
            "domain": "financial-reporting", "standard": "IFRS", "tier": 2,
        }}), {})
        self.assertIn("Rule body", server.get_skill("ifrs-standard")["markdown"])

    def test_missing_required_companion_is_explicitly_unavailable(self):
        self.write("child", dependencies=["absent"])
        with self.assertRaisesRegex(server.ToolInputError, "required companion unavailable: absent"):
            server.get_skill("child")


def metadata_document(fields="", name="child"):
    return f"---\nname: {name}\njurisdiction: XX\n{fields}---\n\n# Fictional\n\nFictional body.\n"


class PublicationMetadataTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.patch = patch.object(server, "PACKAGES_DIR", self.root)
        self.patch.start()
        server._index.cache_clear()
        self.addCleanup(self.temp.cleanup)
        self.addCleanup(self.patch.stop)
        self.addCleanup(server._index.cache_clear)

    def write(self, fields="", name="child", folder="xx"):
        path = self.root / folder / f"{name}.md"
        path.parent.mkdir(exist_ok=True)
        path.write_text(metadata_document(fields, name), encoding="utf-8")
        return path

    def assert_ambiguous(self):
        for read in (server.list_skills, lambda: server.get_skill("child"),
                     lambda: server.get_skill_sections("child"), lambda: server.search_skills("Fictional")):
            with self.assertRaisesRegex(server.ToolInputError, "(?i)publication metadata"):
                read()

    def test_duplicate_source_hold_in_both_orders_is_rejected(self):
        for fields in ("status: needs_sources\nstatus: active\n", "status: active\nstatus: needs_sources\n"):
            with self.subTest(fields=fields):
                server._index.cache_clear()
                self.write(fields)
                self.assert_ambiguous()

    def test_duplicate_dependencies_in_both_orders_are_rejected(self):
        self.write("status: needs_sources\n", "parent")
        for fields in ("depends_on: [parent]\ndepends_on: []\n", "depends_on: []\ndepends_on: [parent]\n"):
            with self.subTest(fields=fields):
                server._index.cache_clear()
                self.write(fields)
                self.assert_ambiguous()

    def test_duplicate_identity_cannot_reassign_a_hold(self):
        self.write("name: other\nstatus: needs_sources\n")
        self.assert_ambiguous()

    def test_quoted_merged_and_aliased_duplicate_keys_are_rejected(self):
        for fields in (
            '"status": needs_sources\nstatus: active\n',
            "defaults: &base\n  status: needs_sources\n<<: *base\nstatus: active\n",
            "status: active\ndefaults: &base\n  status: needs_sources\n<<: *base\n",
            "key: &key status\n*key: needs_sources\nstatus: active\n",
            "defaults: &base\n  depends_on: [parent]\n<<: *base\ndepends_on: []\n",
        ):
            with self.subTest(fields=fields):
                server._index.cache_clear()
                self.write(fields)
                self.assert_ambiguous()

    def test_publication_critical_types_are_not_coerced_or_discarded(self):
        for fields in ("status: null\n", "status: []\n", "status: false\n", "status: ''\n",
                       "depends_on: parent\n", "depends_on: null\n", "depends_on: {}\n",
                       "depends_on: [false]\n", "depends_on: ['']\n", "depends_on: [[parent]]\n"):
            with self.subTest(fields=fields):
                server._index.cache_clear()
                self.write(fields)
                self.assert_ambiguous()
        self.write()
        self.write(name="false")
        server._index.cache_clear()
        with self.assertRaisesRegex(server.ToolInputError, "(?i)publication metadata name"):
            server.list_skills()

    def test_unrelated_bad_description_still_salvages_usable_metadata(self):
        self.write("description: Fictional: legacy description\nstatus: draft\ndepends_on: []\n")
        self.assertEqual(server.list_skills()["total"], 1)
        self.assertIn("Fictional body.", server.get_skill("child")["markdown"])

    def test_unrelated_fallback_preserves_explicit_and_dependency_holds(self):
        self.write("description: Fictional: legacy description\nstatus: NEEDS_SOURCES\n", "parent")
        self.write("description: Fictional: legacy description\ndepends_on: [parent]\n")
        self.assertEqual(server.list_skills()["total"], 0)
        with self.assertRaisesRegex(server.ToolInputError, "required companion"):
            server.get_skill("child")
        with self.assertRaisesRegex(server.ToolInputError, "held from publication"):
            server.get_skill("parent")

    def test_fallback_cannot_discard_malformed_or_duplicate_critical_fields(self):
        for fields in (
            "description: Fictional: legacy description\nstatus: [needs_sources\n",
            "description: Fictional: legacy description\ndepends_on: [parent\n",
            "description: Fictional: legacy description\nstatus: needs_sources\nstatus: active\n",
            'description: Fictional: legacy description\n"status": needs_sources\n',
            "description: Fictional: legacy description\ndefaults: &base\n  status: needs_sources\n<<: *base\n",
            "description: Fictional: legacy description\n  status: needs_sources\n",
            'description: Fictional: legacy description\n  "depends_on": [parent]\n',
            "description: Fictional: legacy description\n  <<: {status: needs_sources}\n",
            "key: &key status\ndescription: Fictional: legacy description\n  *key: needs_sources\n",
        ):
            with self.subTest(fields=fields):
                server._index.cache_clear()
                self.write(fields)
                self.assert_ambiguous()

    def test_warm_catalogue_cannot_fall_back_to_old_usable_metadata(self):
        self.write()
        self.assertEqual(server.list_skills()["total"], 1)
        self.write("status: needs_sources\nstatus: active\n")
        self.assert_ambiguous()

    def test_warm_known_alias_cannot_erase_an_ambiguous_hold(self):
        self.write(folder="aa")
        self.write(folder="zz")
        self.assertEqual(server.list_skills()["total"], 1)
        self.write("status: needs_sources\nstatus: active\n", folder="zz")
        self.assert_ambiguous()

    def test_warm_parent_ambiguity_blocks_dependent_reads_and_inventory(self):
        self.write(name="parent")
        self.write("depends_on: [parent]\n")
        self.assertEqual(server.list_skills()["total"], 2)
        self.write("status: needs_sources\nstatus: active\n", "parent")
        self.assert_ambiguous()

    def test_valid_drafts_non_tax_and_noncritical_legacy_metadata_remain_usable(self):
        self.write("status: draft\ntier: 2\ndescription: first\ndescription: second\n"
                   "domain: financial-reporting\nstandard: IFRS\n"
                   "extra: {status: unrelated, name: nested, depends_on: not-publication-metadata}\n")
        self.assertEqual(server.list_skills()["total"], 1)
        self.assertIn("Fictional body.", server.get_skill("child")["markdown"])
        meta, body = server._parse_frontmatter(metadata_document("description: |\n  status: literal body text\n"))
        self.assertEqual(meta["description"], "status: literal body text")
        self.assertEqual(body, "# Fictional\n\nFictional body.\n")
        self.write("description: |\n  status: literal text, not a hold\nlegacy: Fictional: legacy value\n")
        self.assertIn("Fictional body.", server.get_skill("child")["markdown"])

    def test_nonoverlapping_merge_and_alias_values_preserve_valid_holds(self):
        self.write("defaults: &base\n  status: needs_sources\n<<: *base\n", "parent")
        self.write("prerequisites: &deps [parent]\ndepends_on: *deps\n")
        self.assertEqual(server.list_skills()["total"], 0)
        with self.assertRaisesRegex(server.ToolInputError, "required companion"):
            server.get_skill("child")


if __name__ == "__main__":
    unittest.main()
