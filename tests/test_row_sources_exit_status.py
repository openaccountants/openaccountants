"""Offline CLI gates: unavailable evidence must not produce a green exit."""

import contextlib
import importlib.util
import io
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check-row-sources.py"
SPEC = importlib.util.spec_from_file_location("row_sources_exit_status", SCRIPT)
reader = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(reader)


class FigureReaderExitStatus(unittest.TestCase):
    def test_failed_diff_cannot_pass_as_empty(self):
        failure = subprocess.CompletedProcess(["git", "diff"], 128, "", "fatal: no merge base")
        with mock.patch.object(reader.subprocess, "run", return_value=failure), \
                self.assertRaisesRegex(SystemExit, "git diff exited 128.*no merge base"):
            reader.main(["--changed-only"])

    def test_successful_empty_diff_is_valid(self):
        empty = subprocess.CompletedProcess(["git", "diff"], 0, "", "")
        with mock.patch.object(reader.subprocess, "run", return_value=empty):
            self.assertEqual(reader.changed_files(), [])

    def test_changed_guide_path_stays_intact(self):
        path = "skills/canada/ontario/guide été.md"
        diff = subprocess.CompletedProcess(["git", "diff"], 0, f"{path}\0skills/canada/README.md\0", "")
        with mock.patch.object(reader.subprocess, "run", return_value=diff) as run:
            self.assertEqual(reader.changed_files(), [path])
            self.assertIn("-z", run.call_args.args[0])

    def run_cli(self, results):
        with tempfile.TemporaryDirectory() as directory:
            paths = []
            for index in range(len(results)):
                path = Path(directory) / f"guide-{index}.md"
                path.write_text("---\nname: fixture\ntier: 2\n---\n", encoding="utf-8")
                paths.append(str(path))
            output = io.StringIO()
            with mock.patch.object(reader, "check_text", side_effect=results), \
                    mock.patch.dict(os.environ, {"GITHUB_STEP_SUMMARY": ""}), \
                    contextlib.redirect_stdout(output):
                status = reader.main(paths)
            return status, output.getvalue()

    def test_readable_matching_rows_pass(self):
        status, report = self.run_cli([(18, [], [])])
        self.assertEqual(status, 0)
        self.assertIn("18 rows checked, 0 figure(s)", report)

    def test_all_unreadable_rows_fail_without_inventing_a_miss(self):
        unknown = [(["https://example.invalid/source"], "| Rate | 3% |")]
        status, report = self.run_cli([(25, [], unknown * 25)])
        self.assertEqual(status, 1)
        self.assertIn("0 figure(s) not found", report)
        self.assertIn("25 row(s) whose page could not be read", report)
        self.assertIn("Total unreadable rows: 25", report)

    def test_later_readable_file_does_not_clear_an_unreadable_file(self):
        unknown = [(["https://example.invalid/source"], "| Rate | 3% |")]
        status, report = self.run_cli([(1, [], unknown), (18, [], [])])
        self.assertEqual(status, 1)
        self.assertIn("Total unreadable rows: 1", report)

    def test_literal_misses_still_fail(self):
        missing = [("3%", ["https://example.invalid/source"], "| Rate | 3% |")]
        status, report = self.run_cli([(1, missing, [])])
        self.assertEqual(status, 1)
        self.assertIn("Total misses: 1", report)

    def test_no_eligible_files_pass(self):
        status, report = self.run_cli([])
        self.assertEqual(status, 0)
        self.assertIn("No changed skill files.", report)


if __name__ == "__main__":
    unittest.main()
