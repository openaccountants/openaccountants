"""Exercise public reporting with fake API responses and no GitHub writes."""
import importlib.util
import os
from pathlib import Path
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

import yaml


GH = Path(__file__).resolve().parents[1] / ".github"
HEAD = "a" * 40


class ClaimsGateRouting(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.spec_from_file_location("gate", GH / "claims-gate.py")
        self.gate = importlib.util.module_from_spec(spec)
        with patch.dict(os.environ, {"GITHUB_TOKEN": "unused", "PROOF_STATUS_CREATOR": "proof"}, clear=True):
            spec.loader.exec_module(self.gate)

    def test_validation_request_reads_default_branch_only(self):
        workflow = yaml.safe_load((GH / "workflows/claims-gate.yml").read_text())
        events = workflow[True]  # PyYAML parses an unquoted on as True
        validator = yaml.safe_load((GH / "workflows/validate.yml").read_text())
        self.assertEqual(events["workflow_run"], {"workflows": [validator["name"]], "types": ["requested"]})
        self.assertNotIn("pull_request_target", events)
        job = workflow["jobs"]["gate"]
        self.assertIn("github.event.workflow_run.event == 'pull_request'", job["if"])
        checkout, report = job["steps"]
        self.assertEqual(checkout["with"], {"ref": "${{ github.event.repository.default_branch }}",
                                            "persist-credentials": False})
        self.assertEqual(report["env"]["SHA"], "${{ github.event.workflow_run.head_sha || github.event.sha }}")

    def test_fork_on_page_two_and_stale_head(self):
        gate = self.gate
        fork = {"number": 123, "head": {"sha": HEAD, "repo": {"fork": True}}}
        for requested in (HEAD, "c" * 40):
            pages = [
                ([{"number": 1, "head": {"sha": "b" * 40}}], {"Link": '<page2>; rel="next"'}),
                ([fork], {}),
            ]
            with patch.object(gate, "api", side_effect=pages) as api, patch.object(gate, "evaluate") as evaluate, \
                    patch("sys.argv", ["gate", "--sha", requested]), self.assertRaises(SystemExit) as result:
                gate.main()
            self.assertEqual(result.exception.code, 0)
            self.assertIn("/pulls?state=open", api.call_args_list[0].args[0])
            if requested == HEAD:
                evaluate.assert_called_once_with(fork)
            else:
                evaluate.assert_not_called()

    def test_only_absent_base_files_are_expected_404s(self):
        error = HTTPError("https://api.github.com/", 404, "Not Found", {}, None)
        self.addCleanup(error.close)
        with patch("urllib.request.urlopen", side_effect=error) as request:
            with self.assertRaises(HTTPError):
                self.gate.evaluate({"number": 1, "head": {"sha": HEAD}, "base": {"ref": "main"}})
            self.assertEqual(request.call_count, 1)
            with self.assertRaises(HTTPError):
                self.gate.api("repos/example/library/statuses/" + HEAD, "POST", {"state": "pending"})
            self.assertEqual(self.gate.api("repos/example/library/contents/new.md?ref=main"), (None, None))

    def test_absent_proofs_stay_pending(self):
        gate = self.gate
        pr = {"number": 1, "head": {"sha": HEAD}, "base": {"ref": "main"}}
        with patch.object(gate, "changed_skill_files", return_value=["skills/example/test.md"]), \
                patch.object(gate, "api", return_value=([], {})) as api, patch("builtins.print"):
            gate.evaluate(pr)
        path, method, body = api.call_args.args
        self.assertTrue(path.endswith("/statuses/" + HEAD))
        self.assertEqual((method, body["context"], body["state"]), ("POST", "oa/claims-gate", "pending"))
