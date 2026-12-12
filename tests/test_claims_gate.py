"""One Guide's successful checks must never clear a sibling's hold."""
import importlib.util
import os
from pathlib import Path
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "claims_gate", Path(__file__).resolve().parents[1] / ".github" / "claims-gate.py"
)
gate = importlib.util.module_from_spec(spec)
with patch.dict(os.environ, GITHUB_TOKEN="unused", PROOF_STATUS_CREATOR="checker"):
    spec.loader.exec_module(gate)


def pair(slug, state="success", revision="a", creator="checker"):
    url = f"https://github.com/openaccountants/oa-claims/blob/{revision * 40}/checks/{slug}.json"
    return [
        {"creator": {"login": creator}, "target_url": url, "context": mark, "state": verdict}
        for mark, verdict in zip(gate.MARKS, ["success", state])
    ]


class ClaimsGate(unittest.TestCase):
    files = ["skills/us/federal/return.md", "skills/us/federal/partnership.md", "skills/us/gains.md"]

    def setUp(self):
        self.passing = pair("return") + pair("partnership")

    def test_sibling_success_cannot_mask_failure(self):
        state, reason = gate.proof_status(self.files, self.passing + pair("gains", "failure"))
        self.assertEqual(state, "pending")
        self.assertIn("gains oa/changed-lines=failure", reason)

    def test_missing_or_unrelated_proof_does_not_count(self):
        for other in [[], pair("other"), pair("gains", creator="other"),
                      [dict(item, target_url=None) for item in pair("gains")]]:
            self.assertEqual(gate.proof_status(self.files, self.passing + other)[0], "pending")

    def test_unidentified_retry_cannot_reuse_stale_green_marks(self):
        retry = [dict(pair("gains", "failure")[1], target_url=None)]
        history = self.passing + retry + pair("gains")
        self.assertEqual(gate.proof_status(self.files, history)[0], "pending")
        self.assertEqual(gate.proof_status(self.files, pair("gains") + history)[0], "success")

    def test_retry_replaces_only_its_own_marks_and_needs_both(self):
        old = self.passing + pair("gains", "failure")
        self.assertEqual(gate.proof_status(self.files, pair("gains", revision="b") + old)[0], "success")
        split = self.passing + pair("gains", revision="b")[:1] + pair("gains")
        self.assertEqual(gate.proof_status(self.files, split)[0], "pending")
        self.assertEqual(gate.proof_status(self.files, old + pair("gains", revision="c"))[0], "pending")

    def test_ambiguous_slugs_are_held(self):
        self.assertEqual(gate.proof_status(self.files + ["skills/other/return.md"],
                                           self.passing + pair("gains"))[0], "pending")

    def test_existing_head_requirement_and_single_file(self):
        self.assertEqual(gate.proof_status(self.files[:1], pair("return"))[0], "success")
        self.assertEqual(gate.proof_status(self.files[:1], pair("return", "failure"))[0], "pending")
        with patch.object(gate, "CREATOR", ""):
            self.assertEqual(gate.proof_status(self.files, self.passing + pair("gains"))[0], "pending")

    def test_no_guide_change_needs_no_proof(self):
        with patch.object(gate, "changed_skill_files", return_value=[]), patch.object(gate, "api") as api:
            gate.evaluate({"head": {"sha": "abc"}, "number": 1})
            api.assert_called_once()
            self.assertEqual(api.call_args.args[2]["state"], "success")

    def test_receipts_past_first_page_count(self):
        with patch.object(gate, "changed_skill_files", return_value=self.files), patch.object(gate, "api") as api:
            api.side_effect = [(self.passing, {"Link": '<https://example.test/next>; rel="next"'}),
                               (pair("gains"), {}), ({}, {})]
            gate.evaluate({"head": {"sha": "abc"}, "number": 1})
            self.assertEqual(api.call_args.args[2]["state"], "success")
