"""Exercise real Git collection and the workflow entry point, with HTTP stubbed."""
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone
import importlib.util
import io
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import urllib.error

import yaml

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "scripts/deliver-to-platform.py"
spec = importlib.util.spec_from_file_location("delivery_runner", RUNNER)
delivery = importlib.util.module_from_spec(spec)
spec.loader.exec_module(delivery)


class GitFixture:
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name) / "repo"
        self.repo.mkdir()
        self.git("init", "--initial-branch=main")
        self.git("config", "user.name", "Fixture Maintainer")
        self.git("config", "user.email", "maintainer@example.test")
        self.git("config", "commit.gpgsign", "false")
        hooks = self.repo / ".git/empty-hooks"
        hooks.mkdir()
        self.git("config", "core.hooksPath", str(hooks))
        (self.repo / "scripts").mkdir()
        shutil.copyfile(RUNNER, self.repo / "scripts/deliver-to-platform.py")
        self.base = self.commit({"README.md": "Fixture only"}, "Setup", "setup@example.test")

    def git(self, *args, env=None):
        return subprocess.check_output(["git", "-C", str(self.repo), *args],
                                       env=env, encoding="utf-8", stderr=subprocess.PIPE).strip()

    def commit(self, files, name="Alice Writer", email="alice@example.test", committer=None, date=None):
        for path, text in files.items():
            target = self.repo / path
            target.parent.mkdir(parents=True, exist_ok=True)
            if text is None:
                target.unlink()
            else:
                target.write_text(text, encoding="utf-8")
        self.git("add", "-A")
        env = {**os.environ, "GIT_AUTHOR_NAME": name, "GIT_AUTHOR_EMAIL": email,
               "GIT_COMMITTER_NAME": name, "GIT_COMMITTER_EMAIL": committer or email}
        if date:
            env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
        self.git("commit", "-m", "Fictional test fixture", env=env)
        return self.git("rev-parse", "HEAD")

    def plan(self, since=None, head="HEAD"):
        return delivery.collect_batches(self.repo, since or self.base, head)


@unittest.skipUnless(shutil.which("git") and shutil.which("bash"), "requires git and bash")
class IngestWorkflowTests(GitFixture, unittest.TestCase):
    def run_workflow(self, api_failure=False, event="push", stale_event_head=False,
                     only_path="", since_override=None):
        old = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
        self.commit({"skills/mt/recovery.md": "unchanged"}, date=old)
        self.commit({"skills/mt/example.md": "old", "skills/mt/removed.md": "old",
                     "skills/mt/old-name.md": "old"})
        since = self.git("rev-parse", "HEAD")
        self.git("mv", "skills/mt/old-name.md", "skills/mt/renamed.md")
        self.commit({"skills/mt/example.md": "changed", "skills/mt/new.md": "new",
                     "skills/mt/removed.md": None, "README.md": "not a skill"})
        head = self.commit({"skills/mt/bot-only.md": "bot"}, "Sync", delivery.SYNC_BOT)
        workflow = yaml.safe_load((ROOT / ".github/workflows/ingest-to-platform.yml").read_text())
        script = workflow["jobs"]["ring"]["steps"][-1]["run"]
        harness = Path(self.temp.name) / "network-boundary.py"
        harness.write_text('''
import importlib.util,json,os,sys
spec=importlib.util.spec_from_file_location("runner",sys.argv[1])
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
def post(url,body,secret):
    if url==module.PLATFORM:
        print("CAPTURED_BODY="+json.dumps(body),file=sys.stderr)
        return {"ok":True,"accepted":len(body["paths"])}
    if url==module.PLATFORM+"/verify":
        return {"outcomes":[{"path":path,"status":"match"} for path in body["paths"]]}
    raise AssertionError("Unexpected network destination")
module.post=post
def work_list(*args):
    if os.environ.get("EXPECT_SCOPED") == "1":
        raise AssertionError("Scoped recovery must not access the shared work list")
    return {}
module.read_work_list=work_list
module.save_work_list=work_list
raise SystemExit(module.main(sys.argv[2:]))
''')
        # Execute the YAML Bash unchanged. Replace only the Python HTTP boundary;
        # collection still uses the real runner and a real repository.
        shim = "python3() { " + shlex.quote(sys.executable) + " " + shlex.quote(str(harness)) + ' "$@"; }\n'
        env = {**os.environ, "PLATFORM_INGEST_SECRET": "synthetic-test-value",
               "SINCE_SHA": since_override if since_override is not None else ("unreadable-commit" if api_failure else since),
               "HEAD_SHA": since if stale_event_head else head, "DELIVERY_EVENT": event,
               "ONLY_PATH": only_path,
               "EXPECT_SCOPED": "1" if event == "workflow_dispatch" and only_path else "0",
               "PAYLOAD": json.dumps([{"id": head, "author": {"name": "Writer"}}])}
        return subprocess.run([shutil.which("bash"), "--noprofile", "--norc"],
                              input=shim + script, cwd=self.repo, env=env,
                              text=True, capture_output=True)

    def test_human_commit_without_file_attributes_reaches_platform(self):
        result = self.run_workflow()
        self.assertEqual(result.returncode, 0, result.stderr)
        bodies = [json.loads(line.removeprefix("CAPTURED_BODY="))
                  for line in result.stderr.splitlines() if line.startswith("CAPTURED_BODY=")]
        self.assertEqual(len(bodies), 1)
        self.assertEqual(bodies[0]["headSha"], self.git("rev-parse", "HEAD"))
        self.assertEqual(bodies[0]["paths"], ["skills/mt/example.md", "skills/mt/new.md", "skills/mt/old-name.md", "skills/mt/removed.md", "skills/mt/renamed.md"])
        self.assertEqual(bodies[0]["deletedPaths"], ["skills/mt/old-name.md", "skills/mt/removed.md"])
        self.assertEqual(bodies[0]["authors"][0]["email"], "alice@example.test")
        self.assertNotIn("synthetic-test-value", result.stdout + result.stderr)

    def test_commit_lookup_failure_does_not_send_partial_ingestion(self):
        result = self.run_workflow(api_failure=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("CAPTURED_BODY=", result.stderr)

    def test_scheduled_sweep_runs_the_same_real_git_collector(self):
        result = self.run_workflow(api_failure=True, event="schedule")
        self.assertEqual(result.returncode, 0, result.stderr)
        bodies = [json.loads(line.removeprefix("CAPTURED_BODY="))
                  for line in result.stderr.splitlines() if line.startswith("CAPTURED_BODY=")]
        self.assertEqual(bodies[0]["headSha"], self.git("rev-parse", "HEAD"))
        self.assertEqual(bodies[0]["paths"], ["skills/mt/example.md", "skills/mt/new.md", "skills/mt/old-name.md", "skills/mt/removed.md", "skills/mt/renamed.md"])
        self.assertEqual(bodies[0]["deletedPaths"], ["skills/mt/old-name.md", "skills/mt/removed.md"])

    def test_queued_event_uses_the_actual_checkout_head(self):
        result = self.run_workflow(stale_event_head=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        bodies = [json.loads(line.removeprefix("CAPTURED_BODY="))
                  for line in result.stderr.splitlines() if line.startswith("CAPTURED_BODY=")]
        self.assertEqual(bodies[0]["headSha"], self.git("rev-parse", "HEAD"))

    def test_manual_single_path_recovers_only_the_unchanged_target(self):
        result = self.run_workflow(event="workflow_dispatch", since_override="",
                                   only_path="skills/mt/recovery.md")
        self.assertEqual(result.returncode, 0, result.stderr)
        bodies = [json.loads(line.removeprefix("CAPTURED_BODY="))
                  for line in result.stderr.splitlines() if line.startswith("CAPTURED_BODY=")]
        self.assertEqual(len(bodies), 1)
        self.assertEqual(bodies[0]["paths"], ["skills/mt/recovery.md"])
        self.assertEqual(bodies[0]["headSha"], self.git("rev-parse", "HEAD"))

    def test_manual_recovery_requires_since_when_no_path_is_given(self):
        result = self.run_workflow(event="workflow_dispatch", since_override="")
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("CAPTURED_BODY=", result.stderr)

    def test_manual_since_keeps_the_normal_range_delivery(self):
        result = self.run_workflow(event="workflow_dispatch")
        self.assertEqual(result.returncode, 0, result.stderr)
        bodies = [json.loads(line.removeprefix("CAPTURED_BODY="))
                  for line in result.stderr.splitlines() if line.startswith("CAPTURED_BODY=")]
        self.assertEqual(bodies[0]["paths"], ["skills/mt/example.md", "skills/mt/new.md",
                         "skills/mt/old-name.md", "skills/mt/removed.md", "skills/mt/renamed.md"])

    def test_manual_recovery_rejects_both_inputs(self):
        result = self.run_workflow(event="workflow_dispatch", only_path="skills/mt/recovery.md")
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("CAPTURED_BODY=", result.stderr)

    def test_manual_path_is_quoted_and_cannot_execute_shell_input(self):
        result = self.run_workflow(event="workflow_dispatch", since_override="",
                                   only_path="skills/mt/recovery.md;$(touch SHOULD_NOT_EXIST)")
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("CAPTURED_BODY=", result.stderr)
        self.assertFalse((self.repo / "SHOULD_NOT_EXIST").exists())

    def assert_nonmanual_path_input_ignored(self, event):
        result = self.run_workflow(event=event, only_path="skills/mt/recovery.md")
        self.assertEqual(result.returncode, 0, result.stderr)
        bodies = [json.loads(line.removeprefix("CAPTURED_BODY="))
                  for line in result.stderr.splitlines() if line.startswith("CAPTURED_BODY=")]
        self.assertNotIn("skills/mt/recovery.md", bodies[0]["paths"])

    def test_single_path_input_cannot_change_push_mode(self):
        self.assert_nonmanual_path_input_ignored("push")

    def test_single_path_input_cannot_change_schedule_mode(self):
        self.assert_nonmanual_path_input_ignored("schedule")

    def test_workflow_keeps_secret_scope_and_uses_one_shared_verified_entry(self):
        doc = yaml.safe_load((ROOT / ".github/workflows/ingest-to-platform.yml").read_text())
        self.assertEqual(doc["permissions"], {"contents": "read"})
        self.assertEqual(list(doc["jobs"]), ["ring"])
        job = doc["jobs"]["ring"]
        self.assertEqual(job["permissions"], {"contents": "read", "issues": "write", "pull-requests": "read", "statuses": "read"})
        self.assertEqual(job["environment"], "production")
        self.assertEqual(job["if"], "github.ref == 'refs/heads/main'")
        self.assertEqual(job["steps"][0]["with"]["fetch-depth"], 0)
        self.assertFalse(job["steps"][0]["with"]["persist-credentials"])
        self.assertEqual(job["steps"][0]["with"]["ref"], "main")
        self.assertEqual(doc["concurrency"], {"group": "platform-skill-delivery", "queue": "max"})
        events = doc.get("on", doc.get(True))
        self.assertEqual(events["push"]["paths"], ["skills/**"])
        self.assertEqual(events["schedule"], [{"cron": "17 6 * * *"}])
        self.assertFalse(events["workflow_dispatch"]["inputs"]["since_sha"]["required"])
        self.assertFalse(events["workflow_dispatch"]["inputs"]["only_path"]["required"])
        self.assertEqual(job["steps"][-1]["env"]["ONLY_PATH"], "${{ inputs.only_path }}")
        self.assertNotIn("${{", job["steps"][-1]["run"])
        self.assertIn('--batch-size 5', job["steps"][-1]["run"])
        self.assertIn("--send", job["steps"][-1]["run"])
        self.assertIn("--work-list", job["steps"][-1]["run"])
        self.assertEqual(job["steps"][-1]["env"]["DELIVERY_WORK_LIST_ISSUE"], "1506")
        self.assertEqual(job["steps"][-1]["env"]["SINCE_SHA"], "${{ github.event.before || inputs.since_sha }}")


class DeliveryPlanTests(GitFixture, unittest.TestCase):
    def old_base(self):
        date = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
        self.git("commit", "--amend", "--no-edit", env={**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date})
        self.base = self.git("rev-parse", "HEAD")

    def test_scheduled_boundary_uses_main_history_and_keeps_an_older_merged_writer(self):
        self.old_base()
        self.git("checkout", "-b", "writer")
        old = (datetime.now(timezone.utc) - timedelta(days=20)).isoformat()
        self.commit({"skills/mt/older-branch.md": "writer"}, date=old)
        self.git("checkout", "main")
        self.commit({"docs/current.md": "current"})
        self.git("merge", "--no-ff", "writer", "-m", "Merge old writing today")
        since = delivery.lookback_since(self.repo, "HEAD", 7)
        self.assertEqual(since, self.base)
        self.assertEqual(self.plan(since)[0]["paths"], ["skills/mt/older-branch.md"])

    def test_recent_root_is_included_and_invalid_lookback_is_rejected(self):
        self.assertEqual(delivery.lookback_since(self.repo, "HEAD", 7), "0" * 40)
        with self.assertRaises(ValueError):
            delivery.lookback_since(self.repo, "HEAD", 0)

    def test_outstanding_paths_outlive_lookback_and_use_current_source_and_writer(self):
        self.old_base()
        old = (datetime.now(timezone.utc) - timedelta(days=20)).isoformat()
        path = "skills/mt/old-failure.md"
        self.commit({path: "first"}, date=old)
        self.commit({path: "latest"}, "Latest Writer", "latest@example.test", date=old)
        self.commit({"README.md": "later unrelated work"})
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(delivery.collect_batches(self.repo, head, head), [])
        batches = delivery.collect_batches(self.repo, head, head, retry_paths=[path])
        self.assertEqual(batches[0]["paths"], [path])
        self.assertEqual(batches[0]["headSha"], head)
        self.assertEqual(batches[0]["authors"][0]["email"], "latest@example.test")

    def test_outstanding_deleted_path_becomes_a_current_withdrawal(self):
        path = "skills/mt/retired-failure.md"
        self.commit({path: "old"})
        head = self.commit({path: None})
        batches = delivery.collect_batches(self.repo, head, head, retry_paths=[path])
        self.assertEqual(batches[0]["deletedPaths"], [path])

    def test_a_shallow_history_cannot_claim_a_complete_sweep(self):
        self.commit({"skills/mt/recent.md": "fixture"})
        shallow = Path(self.temp.name) / "shallow"
        subprocess.run(["git", "clone", "--depth=1", self.repo.as_uri(), str(shallow)], check=True, capture_output=True)
        with self.assertRaises(ValueError):
            delivery.lookback_since(shallow, "HEAD", 7)
        with self.assertRaises(ValueError):
            delivery.collect_batches(shallow, "0" * 40)

    def test_retry_recovers_a_path_added_and_removed_on_a_merged_branch(self):
        path = "skills/mt/branch-only-retired.md"
        self.git("checkout", "-b", "writer")
        self.commit({path: "old"}, "Original Writer", "original@example.test")
        self.commit({path: None}, "Retiring Writer", "retiring@example.test")
        self.git("checkout", "main")
        self.commit({"README.md": "main moved"})
        self.git("merge", "--no-ff", "writer", "-m", "Merge retired branch source")
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(self.git("log", "-1", "--format=%H", head, "--", path), "")
        batches = delivery.collect_batches(self.repo, head, head, retry_paths=[path])
        self.assertEqual(batches, [{"headSha": head, "paths": [path], "deletedPaths": [path],
                                   "authors": [delivery.author("Retiring Writer", "retiring@example.test")]}])

    def test_retry_recovers_a_human_merge_of_bot_written_source(self):
        path = "skills/mt/accepted-merge-source.md"
        self.git("checkout", "-b", "source")
        self.commit({path: "accepted source"}, "Sync", delivery.SYNC_BOT)
        self.git("checkout", "main")
        self.commit({"README.md": "main moved"})
        self.git("merge", "--no-ff", "source", "-m", "Accept source")
        head = self.commit({"README.md": "later unrelated work"})
        batches = delivery.collect_batches(self.repo, head, head, retry_paths=[path])
        self.assertEqual(batches, [{"headSha": head, "paths": [path],
                                   "authors": [delivery.author("Fixture Maintainer", "maintainer@example.test")]}])

    def test_retry_does_not_invent_a_writer_for_bot_only_history(self):
        path = "skills/mt/bot-only-retry.md"
        self.commit({path: "bot source"}, "Sync", delivery.SYNC_BOT)
        head = self.commit({"README.md": "later unrelated work"})
        with self.assertRaisesRegex(ValueError, "no confirmed human writer"):
            delivery.collect_batches(self.repo, head, head, retry_paths=[path])

    def test_retry_without_any_source_history_fails_before_any_delivery(self):
        with self.assertRaisesRegex(ValueError, "no reachable source history"):
            delivery.collect_batches(self.repo, self.base, retry_paths=["skills/mt/never-existed.md"])

    def test_collection_needs_no_file_blobs_or_network_from_a_full_partial_clone(self):
        self.commit({"skills/mt/recent.md": "fixture"})
        self.git("config", "uploadpack.allowFilter", "true")
        partial = Path(self.temp.name) / "partial"
        subprocess.run(["git", "clone", "--filter=blob:none", "--no-checkout", self.repo.as_uri(), str(partial)], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(partial), "remote", "set-url", "origin", (Path(self.temp.name) / "missing-source").as_uri()], check=True)
        batches = delivery.collect_batches(partial, self.base)
        self.assertEqual(batches[0]["paths"], ["skills/mt/recent.md"])
        self.assertEqual(batches[0]["authors"][0]["email"], "alice@example.test")

    def test_smaller_workflow_batches_preserve_every_path_and_author(self):
        paths = {f"skills/mt/topic-{i:04}.md": "Fictional test" for i in range(2210)}
        self.commit(paths)
        batches = delivery.collect_batches(self.repo, self.base, batch_size=20)
        self.assertEqual(len(batches), 111)
        self.assertEqual(sorted(path for batch in batches for path in batch["paths"]), sorted(paths))
        self.assertTrue(all(len(batch["paths"]) <= 20 and len(batch["authors"]) == 1 for batch in batches))
        for size in (0, -1, 201):
            with self.assertRaises(ValueError):
                delivery.collect_batches(self.repo, self.base, batch_size=size)

    def test_2210_file_change_has_twelve_complete_batches(self):
        paths = {f"skills/mt/topic-{i:04}.md": "Fictional test" for i in range(2210)}
        head = self.commit(paths)
        batches = self.plan()
        self.assertEqual(len(batches), 12)
        self.assertTrue(all(len(batch["paths"]) <= 200 and batch["headSha"] == head for batch in batches))
        delivered = [path for batch in batches for path in batch["paths"]]
        self.assertEqual(sorted(delivered), sorted(paths))
        self.assertEqual(len(set(delivered)), 2210)

    def test_last_human_writer_is_kept_separate_for_each_file(self):
        self.commit({"skills/mt/a.md": "Alice", "skills/mt/shared.md": "Alice"})
        self.commit({"skills/mt/b.md": "Bob", "skills/mt/shared.md": "Bob"}, "Bob Writer", "bob@example.test")
        owners = {path: batch["authors"][0]["email"] for batch in self.plan() for path in batch["paths"]}
        self.assertEqual(owners, {"skills/mt/a.md": "alice@example.test", "skills/mt/b.md": "bob@example.test", "skills/mt/shared.md": "bob@example.test"})
        self.assertTrue(all(len(batch["authors"]) == 1 for batch in self.plan()))

    def test_both_sync_bot_author_and_committer_are_excluded(self):
        self.commit({"skills/mt/human.md": "human"})
        self.commit({"skills/mt/author-bot.md": "bot"}, "Sync", delivery.SYNC_BOT)
        self.commit({"skills/mt/committer-bot.md": "bot"}, committer=delivery.SYNC_BOT)
        self.assertEqual(self.plan()[0]["paths"], ["skills/mt/human.md"])

    def test_removed_skills_are_delivered_but_non_skill_paths_are_not(self):
        self.commit({"skills/mt/removed.md": "old"})
        self.commit({"skills/mt/removed.md": None, "skills/mt/README.md": "index",
                     "skills/mt/references.md": "references", "skills/templates/a.md": "template",
                     "skills/_templates/b.md": "template", "skills/root.md": "index",
                     "skills/mt/real.md": "skill"})
        self.assertEqual(self.plan()[0]["paths"], ["skills/mt/real.md", "skills/mt/removed.md"])
        self.assertEqual(self.plan()[0]["deletedPaths"], ["skills/mt/removed.md"])

    def test_deletion_only_range_still_delivers_a_withdrawal(self):
        before = self.commit({"skills/mt/retired.md": "old"})
        head = self.commit({"skills/mt/retired.md": None})
        self.assertEqual(self.plan(before)[0], {
            "headSha": head, "paths": ["skills/mt/retired.md"],
            "deletedPaths": ["skills/mt/retired.md"],
            "authors": [delivery.author("Alice Writer", "alice@example.test")],
        })

    def test_a_readded_file_is_never_sent_as_a_withdrawal(self):
        self.commit({"skills/mt/readded.md": "old"})
        self.commit({"skills/mt/readded.md": None})
        self.commit({"skills/mt/readded.md": "new"})
        self.assertEqual(self.plan()[0]["paths"], ["skills/mt/readded.md"])
        self.assertNotIn("deletedPaths", self.plan()[0])

    def test_sparse_or_dirty_working_copy_does_not_hide_a_committed_file(self):
        self.commit({"skills/mt/a.md": "skill"})
        (self.repo / "skills/mt/a.md").unlink()
        self.assertEqual(self.plan()[0]["paths"], ["skills/mt/a.md"])

    def test_merge_keeps_writer_and_only_merge_created_files_use_maintainer(self):
        self.git("checkout", "-b", "writer")
        self.commit({"skills/mt/writer.md": "writer"})
        self.git("checkout", "main")
        self.commit({"docs/example.md": "main"}, "Maintainer", "maintainer@example.test")
        self.git("merge", "--no-ff", "--no-commit", "writer")
        self.commit({"skills/mt/merge-only.md": "merge-only"}, "Maintainer", "maintainer@example.test")
        owners = {path: batch["authors"][0]["email"] for batch in self.plan() for path in batch["paths"]}
        self.assertEqual(owners, {"skills/mt/writer.md": "alice@example.test", "skills/mt/merge-only.md": "maintainer@example.test"})

    def test_zero_before_sha_collects_initial_history(self):
        self.commit({"skills/mt/a.md": "skill"})
        self.assertEqual(self.plan("0" * 40)[0]["paths"], ["skills/mt/a.md"])

    def test_unrelated_or_missing_revision_fails_before_network(self):
        self.git("checkout", "--orphan", "unrelated")
        self.commit({"docs/other.md": "new root"})
        with self.assertRaises(subprocess.CalledProcessError):
            self.plan()
        with self.assertRaises(subprocess.CalledProcessError):
            self.plan("missing-revision")

    def test_filenames_are_literal_and_log_values_are_escaped(self):
        path = "skills/mt/a;$(touch SHOULD_NOT_EXIST)\n::error::.md"
        self.commit({path: "skill"})
        self.assertEqual(self.plan()[0]["paths"], [path])
        self.assertFalse((self.repo / "SHOULD_NOT_EXIST").exists())
        output = io.StringIO()
        with redirect_stdout(output):
            delivery.report("Path", path=path)
        self.assertEqual(len(output.getvalue().splitlines()), 1)
        self.assertEqual(json.loads(output.getvalue())["path"], path)

    def test_cli_defaults_to_offline_dry_run(self):
        self.commit({"skills/mt/a.md": "skill"})
        result = subprocess.run([sys.executable, str(RUNNER), "--since", self.base],
                                cwd=self.repo, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)["dry_run"])

    def test_noreply_addresses_supply_the_github_login(self):
        self.assertEqual(delivery.author("Writer", "123+writer-name@users.noreply.github.com")["login"], "writer-name")
        self.assertEqual(delivery.author("Writer", "writer-name@users.noreply.github.com")["login"], "writer-name")
        self.assertIsNone(delivery.author("Writer", "writer@example.test")["login"])


class SinglePathDeliveryTests(GitFixture, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.path = "skills/mt/recovery.md"
        self.old = self.commit({self.path: "old target"}, "Original Writer", "original@example.test")
        self.head = self.commit({"skills/mt/unrelated.md": "new unrelated target"},
                                "Other Writer", "other@example.test")

    def invoke(self, args, reply=None):
        output = io.StringIO()
        with mock.patch.object(delivery.Path, "cwd", return_value=self.repo), \
             mock.patch.object(delivery, "read_work_list", return_value={"skills/mt/pending.md": "failed"}) as read, \
             mock.patch.object(delivery, "save_work_list") as save, \
             mock.patch.object(delivery, "issue_api") as issue, \
             mock.patch.object(delivery, "post", side_effect=reply or AssertionError("Dry run must not POST")) as post, \
             mock.patch.dict(os.environ, {"PLATFORM_INGEST_SECRET": "synthetic-test-value"}), \
             redirect_stdout(output):
            result = delivery.main(args)
        read.assert_not_called()
        save.assert_not_called()
        issue.assert_not_called()
        return result, output.getvalue(), post

    def test_exact_path_pins_current_head_and_never_merges_pending_or_changed_paths(self):
        with mock.patch.object(delivery, "collect_batches", wraps=delivery.collect_batches) as collect:
            result, output, post = self.invoke(["--only-path", self.path, "--head", self.old,
                                                "--batch-size", "200"])
        self.assertEqual(result, 0)
        plan = json.loads(output)
        self.assertTrue(plan["dry_run"])
        self.assertEqual(plan["batches"], [{"headSha": self.head, "paths": [self.path],
                                          "authors": [delivery.author("Original Writer", "original@example.test")]}])
        self.assertEqual(collect.call_args.args, (self.repo, self.head, self.head, 1, [self.path]))
        post.assert_not_called()

    def test_scoped_send_retains_the_existing_acknowledgement_and_verification_path(self):
        def reply(url, body, secret):
            self.assertEqual(body["headSha"], self.head)
            self.assertEqual(body["paths"], [self.path])
            return ({"ok": True, "accepted": 1} if url == delivery.PLATFORM else
                    {"outcomes": [{"path": self.path, "status": "match"}]})
        result, output, post = self.invoke(["--only-path", self.path, "--send"], reply)
        self.assertEqual(result, 0)
        self.assertEqual([c.args[0] for c in post.call_args_list],
                         [delivery.PLATFORM, delivery.PLATFORM + "/verify"])
        self.assertNotIn("synthetic-test-value", output)

    def test_scoped_main_advance_is_not_a_successful_queued_delivery(self):
        refusal = urllib.error.HTTPError(delivery.PLATFORM, 503, "moved", {},
                                         io.BytesIO(b"not confirmed as current main"))
        self.addCleanup(refusal.close)
        result, output, post = self.invoke(["--only-path", self.path, "--send"], refusal)
        self.assertEqual(result, 1)
        self.assertEqual(post.call_count, 1)
        self.assertIn("scoped recovery was not delivered", output)

    def test_invalid_missing_deleted_untracked_directory_and_symlink_targets_never_post(self):
        deleted = "skills/mt/deleted.md"
        self.commit({deleted: "previous"})
        self.commit({deleted: None, "skills/mt/directory.md/child.md": "nested"})
        (self.repo / "skills/mt/untracked.md").write_text("not committed")
        (self.repo / "skills/mt/link.md").symlink_to("recovery.md")
        self.git("add", "skills/mt/link.md")
        self.git("commit", "-m", "Synthetic symlink")
        bad = ["", "../skills/mt/recovery.md", "/skills/mt/recovery.md", "skills/mt/../recovery.md",
               "skills//mt/recovery.md", "skills/mt/./recovery.md", "skills/mt/*.md",
               "skills/mt/recovery.md\n", "skills/mt/recovery.md;touch-x", "skills\\mt\\recovery.md",
               "skills/mt/README.md", "skills/mt/references.md", "skills/templates/a.md",
               "skills/mt/missing.md", deleted, "skills/mt/untracked.md", "skills/mt/directory.md",
               "skills/mt/link.md", "docs/not-a-guide.md"]
        for path in bad:
            with self.subTest(path=path), self.assertRaises(ValueError), \
                 mock.patch.object(delivery, "post") as post, \
                 mock.patch.object(delivery, "read_work_list") as read, \
                 mock.patch.object(delivery.Path, "cwd", return_value=self.repo):
                delivery.main(["--only-path", path, "--send"])
            post.assert_not_called()
            read.assert_not_called()

    def test_incompatible_modes_and_empty_since_fail_before_any_io(self):
        for args in (["--only-path", self.path, "--work-list"],
                     ["--only-path", self.path, "--since", self.base],
                     ["--only-path", self.path, "--lookback-days", "7"],
                     ["--since", "", "--work-list", "--send"],
                     ["--since", "   ", "--work-list", "--send"]):
            with self.subTest(args=args), mock.patch.object(delivery, "git") as git, \
                 mock.patch.object(delivery, "read_work_list") as read, \
                 mock.patch.object(delivery, "post") as post, redirect_stdout(io.StringIO()), \
                 mock.patch("sys.stderr", new_callable=io.StringIO), self.assertRaises(SystemExit):
                delivery.main(args)
            git.assert_not_called()
            read.assert_not_called()
            post.assert_not_called()


class DeliveryVerificationTests(unittest.TestCase):
    def setUp(self):
        self.batch = {"headSha": "a" * 40, "paths": ["skills/mt/a.md"], "authors": [{"name": "Writer", "email": "writer@example.test", "login": None}]}
        self.ack = {"ok": True, "accepted": 1}

    def reply(self, state):
        return {"outcomes": [{"path": self.batch["paths"][0], "status": state}]}

    def run_delivery(self, *replies, attempts=3):
        with mock.patch.object(delivery, "post", side_effect=[self.ack, *replies]) as post, mock.patch.object(delivery.time, "sleep") as sleep, redirect_stdout(io.StringIO()):
            result = delivery.deliver(self.batch, "synthetic-secret", attempts=attempts)
        return result, post, sleep

    def test_only_an_actual_match_is_successful(self):
        for state in ("match",):
            with self.subTest(state=state):
                result, post, sleep = self.run_delivery(self.reply(state))
                self.assertTrue(result)
                self.assertEqual(post.call_count, 2)
                sleep.assert_not_called()

    def test_held_superseded_mismatch_and_failed_do_not_report_delivery(self):
        for state in ("held", "superseded", "mismatch", "failed"):
            with self.subTest(state=state):
                self.assertFalse(self.run_delivery(self.reply(state))[0])

    def test_pending_then_match_polls_without_resending(self):
        result, post, sleep = self.run_delivery(self.reply("pending"), self.reply("match"))
        self.assertTrue(result)
        self.assertEqual([call.args[0] for call in post.call_args_list], [delivery.PLATFORM, delivery.PLATFORM + "/verify", delivery.PLATFORM + "/verify"])
        sleep.assert_called_once_with(2)

    def test_withdrawal_must_be_verified_with_the_same_deleted_paths(self):
        self.batch["deletedPaths"] = self.batch["paths"]
        result, post, _ = self.run_delivery(self.reply("match"))
        self.assertTrue(result)
        self.assertEqual(post.call_args_list[1].args[1]["deletedPaths"], self.batch["deletedPaths"])

    def test_pending_timeout_is_a_failure(self):
        result, _, sleep = self.run_delivery(*[self.reply("pending")] * 3)
        self.assertFalse(result)
        self.assertEqual(sleep.call_args_list, [mock.call(2), mock.call(4)])

    def test_transient_verify_network_error_can_recover(self):
        result, _, sleep = self.run_delivery(urllib.error.URLError("offline"), self.reply("match"))
        self.assertTrue(result)
        sleep.assert_called_once_with(2)

    def test_missing_duplicate_extra_and_unknown_outcomes_fail_closed(self):
        path = self.batch["paths"][0]
        bad = [{}, {"outcomes": []}, {"outcomes": None}, {"outcomes": [None]},
               {"outcomes": [{"path": path, "status": "match"}] * 2},
               {"outcomes": [{"path": "skills/mt/other.md", "status": "match"}]},
               self.reply("unknown"), self.reply([])]
        for reply in bad:
            with self.subTest(reply=reply), self.assertRaises(ValueError):
                self.run_delivery(reply)

    def test_partial_or_malformed_ack_is_rejected(self):
        for ack in ({}, {"ok": True, "accepted": 0}, {"ok": True, "accepted": True}):
            with self.subTest(ack=ack), mock.patch.object(delivery, "post", return_value=ack), self.assertRaises(ValueError):
                delivery.deliver(self.batch, "synthetic-secret")

    def test_one_failed_batch_does_not_drop_independent_batches(self):
        with mock.patch.object(delivery, "collect_batches", return_value=[self.batch, self.batch]), mock.patch.object(delivery, "deliver", side_effect=[ValueError("bad reply"), True]) as send, mock.patch.dict(os.environ, {"PLATFORM_INGEST_SECRET": "synthetic-secret"}), redirect_stdout(io.StringIO()):
            result = delivery.main(["--since", "base", "--send"])
        self.assertEqual(result, 1)
        self.assertEqual(send.call_count, 2)

    def test_missing_secret_prevents_delivery(self):
        with mock.patch.object(delivery, "collect_batches", return_value=[self.batch]), mock.patch.object(delivery, "deliver") as send, mock.patch.dict(os.environ, {"PLATFORM_INGEST_SECRET": ""}), self.assertRaises(ValueError):
            delivery.main(["--since", "base", "--send"])
        send.assert_not_called()

    def test_work_list_records_work_before_sending_and_clears_only_confirmed_paths(self):
        second = "skills/mt/b.md"
        batch = {**self.batch, "paths": [self.batch["paths"][0], second]}
        snapshots = []
        def save(pending, head):
            snapshots.append(dict(pending))
        def send(batch, secret, observed):
            self.assertEqual(snapshots[0], {p: "pending" for p in batch["paths"]})
            observed.update({batch["paths"][0]: "match", second: "held"})
            return False
        with mock.patch.object(delivery, "read_work_list", return_value={}), \
             mock.patch.object(delivery, "save_work_list", side_effect=save), \
             mock.patch.object(delivery, "collect_batches", return_value=[batch]), \
             mock.patch.object(delivery, "deliver", side_effect=send), \
             mock.patch.dict(os.environ, {"PLATFORM_INGEST_SECRET": "synthetic-secret"}), redirect_stdout(io.StringIO()):
            result = delivery.main(["--since", "base", "--work-list", "--send"])
        self.assertEqual(result, 0)  # recorded on the work list, not a failed commit
        self.assertEqual(snapshots[-1], {second: "held"})

    def test_a_failed_work_list_write_stops_before_delivery(self):
        with mock.patch.object(delivery, "read_work_list", return_value={}), \
             mock.patch.object(delivery, "save_work_list", side_effect=ValueError("cannot save")), \
             mock.patch.object(delivery, "collect_batches", return_value=[self.batch]), \
             mock.patch.object(delivery, "deliver") as send, \
             mock.patch.dict(os.environ, {"PLATFORM_INGEST_SECRET": "synthetic-secret"}), self.assertRaises(ValueError):
            delivery.main(["--since", "base", "--work-list", "--send"])
        send.assert_not_called()

    def test_a_transport_failure_stays_on_the_work_list(self):
        snapshots = []
        path = self.batch["paths"][0]
        with mock.patch.object(delivery, "read_work_list", return_value={path: "failed"}), \
             mock.patch.object(delivery, "save_work_list", side_effect=lambda pending, head: snapshots.append(dict(pending))), \
             mock.patch.object(delivery, "collect_batches", return_value=[self.batch]) as collect, \
             mock.patch.object(delivery, "deliver", side_effect=urllib.error.URLError("offline")), \
             mock.patch.dict(os.environ, {"PLATFORM_INGEST_SECRET": "synthetic-secret"}), redirect_stdout(io.StringIO()):
            self.assertEqual(delivery.main(["--since", "base", "--work-list", "--send"]), 0)
        self.assertEqual(collect.call_args.args[-1], [path])
        self.assertEqual(snapshots[-1], {path: "failed"})

    def test_http_json_must_be_an_object_and_redirects_are_not_followed(self):
        self.assertIsNone(delivery.NoRedirect().redirect_request(None, None, 302, "redirect", {}, "https://elsewhere.example"))
        with mock.patch.object(delivery.urllib.request, "build_opener") as opener:
            opener.return_value.open.return_value = io.BytesIO(b"[]")
            with self.assertRaises(ValueError):
                delivery.post(delivery.PLATFORM, {}, "synthetic-secret")
            request = opener.return_value.open.call_args.args[0]
            self.assertEqual(request.full_url, delivery.PLATFORM)
            self.assertEqual(request.get_header("Authorization"), "Bearer synthetic-secret")


class WorkListRecordTests(unittest.TestCase):
    def test_full_library_record_round_trips_within_issue_limit(self):
        pending = {f"skills/example/fictional-topic-{i:04}.md": "failed" for i in range(2210)}
        body = delivery.work_list_body(pending, "a" * 40)
        self.assertLess(len(body.encode()), 65_000)
        self.assertEqual(delivery.parse_work_list(body), pending)

    def test_a_missing_or_tampered_record_is_never_an_empty_queue(self):
        for body in ("", "<!-- oa-delivery-work-list-v1:broken= -->"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                delivery.parse_work_list(body)
        for pending in ({"skills/../escape.md": "failed"}, {"skills/mt/a.md": "match"}):
            with self.subTest(pending=pending), self.assertRaises(ValueError):
                delivery.parse_work_list(delivery.work_list_body(pending, "a" * 40))


if __name__ == "__main__":
    unittest.main()
