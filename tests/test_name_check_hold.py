"""Offline guard/bot regressions: synthetic PRs and mocked GitHub only."""
import contextlib
import copy
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest import mock

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / '.github/scripts'))
import name_check_hold as hold

with mock.patch.dict(os.environ, {'REPO': 'org/repo', 'CREATOR': 'claims-bot'}):
    spec = importlib.util.spec_from_file_location('auto_merge_proven', ROOT / '.github/scripts/auto_merge_proven.py')
    merge = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(merge)
merge.CREATOR = 'claims-bot'
HEAD = 'a' * 40


def pr(*labels, head=HEAD):
    return {'number': 7, 'state': 'open', 'draft': False, 'base': {'ref': 'main'},
            'head': {'sha': head, 'repo': {'full_name': 'org/repo'}}, 'mergeable': True,
            'labels': [{'name': label} for label in labels]}


class NameHold(unittest.TestCase):
    def test_clear_and_advisory_labels_do_not_establish_a_hold(self):
        for labels in [(), ('needs-figure-check',), ('review-round-1',)]:
            hold.require_clear(pr(*labels), HEAD)

    def test_explicit_hold_blocks_independently_of_file_approval(self):
        for label in ['name-check-required', 'Name-Check-Required', 'NAME-CHECK-REQUIRED']:
            with self.subTest(label=label), self.assertRaisesRegex(ValueError, 'name-check-required'):
                hold.require_clear(pr(label), HEAD)

    def test_unavailable_malformed_or_closed_pr_fails_closed(self):
        for change in [None, [], {'state': 'closed'}, {'labels': None}, {'labels': {}},
                       {'labels': ['name-check-required']}, {'labels': [{}]}, {'labels': [{'name': ''}]},
                       {'head': None}, {'head': {'sha': 'b' * 40}}]:
            candidate = {**pr(), **change} if isinstance(change, dict) else change
            with self.subTest(candidate=candidate), self.assertRaises(ValueError):
                hold.require_clear(candidate, HEAD)

    def test_cli_uses_live_state_not_a_stale_label_event(self):
        for live, fails in [(pr('name-check-required'), True), (pr(), False),
                            (pr('needs-figure-check'), False), (pr(head='b' * 40), True)]:
            with mock.patch.object(sys, 'argv', ['guard', '--repo', 'org/repo', '--pr', '7', '--head', HEAD]), \
                    mock.patch.object(hold.subprocess, 'run', return_value=mock.Mock(stdout=json.dumps(live))) as api, \
                    mock.patch.dict(os.environ, {'GITHUB_EVENT_NAME': 'pull_request', 'GITHUB_EVENT_ACTION': 'unlabeled'}), \
                    contextlib.redirect_stdout(io.StringIO()):
                if fails:
                    with self.assertRaises(ValueError): hold.main()
                else:
                    hold.main()
                self.assertEqual(api.call_args.args[0], ['gh', 'api', 'repos/org/repo/pulls/7'])
                self.assertTrue(api.call_args.kwargs['check'])

    def test_cli_network_error_or_invalid_json_cannot_pass(self):
        for response in [subprocess.CalledProcessError(1, ['gh']), mock.Mock(stdout='not JSON')]:
            with mock.patch.object(sys, 'argv', ['guard', '--repo', 'org/repo', '--pr', '7', '--head', HEAD]), \
                    mock.patch.object(hold.subprocess, 'run', side_effect=response if isinstance(response, Exception) else None,
                                      return_value=response), self.assertRaises((ValueError, subprocess.CalledProcessError)):
                hold.main()


class MergeRaces(unittest.TestCase):
    def setUp(self):
        self.stack = contextlib.ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
        self.live = [pr()]
        self.listing = pr()
        self.api_reads = 0
        self.files = [{'filename': 'skills/example/synthetic.md', 'status': 'modified'}]
        self.statuses = [{'context': mark, 'state': 'success', 'creator': {'login': 'claims-bot'}} for mark in merge.MARKS]
        self.runs = [{'name': 'guard-derived-trees', 'status': 'completed', 'conclusion': 'success'},
                     {'name': 'validate', 'status': 'completed', 'conclusion': 'success'}]
        def pages(path, key=None):
            if '/pulls?state=' in path: return [self.listing]
            if path.endswith('/files'): return self.files
            if path.endswith('/statuses'): return self.statuses
            if path.endswith('/check-runs'): return self.runs
            raise AssertionError(path)
        def api(path):
            if path.endswith('/branches/main'): return {'commit': {'sha': 'c' * 40}}
            if path.endswith('/pulls/7'):
                index = min(self.api_reads, len(self.live) - 1)
                self.api_reads += 1
                value = self.live[index]
                if isinstance(value, Exception): raise value
                return copy.deepcopy(value)
            raise AssertionError(path)
        self.stack.enter_context(mock.patch.object(merge, 'pages', side_effect=pages))
        self.stack.enter_context(mock.patch.object(merge, 'api', side_effect=api))
        self.file_at = self.stack.enter_context(mock.patch.object(merge, 'file_at', return_value='---\ntier: 2\n---\nsynthetic'))
        self.gh = self.stack.enter_context(mock.patch.object(merge, 'gh', return_value=''))
        self.run = self.stack.enter_context(mock.patch.object(merge.subprocess, 'run', return_value=mock.Mock(returncode=0, stderr='')))
        self.stack.enter_context(mock.patch.dict(os.environ, {'DRY_RUN': '0'}))

    def assert_no_merge(self):
        self.run.assert_not_called()
        self.assertFalse(any(c.args[:2] == ('workflow', 'run') for c in self.gh.call_args_list))

    def test_normal_unheld_proven_pr_merges_exact_head(self):
        merge.main()
        self.assertEqual(self.api_reads, 3)
        self.assertEqual(self.run.call_args.args[0][-2:], ['--match-head-commit', HEAD])
        self.assertTrue(any(c.args[:2] == ('workflow', 'run') for c in self.gh.call_args_list))

    def test_advisory_review_remains_advisory(self):
        self.live = [pr('needs-figure-check')]
        merge.main()
        self.run.assert_called_once()

    def test_already_held_proven_pr_never_reaches_file_or_status_checks(self):
        self.live = [pr('name-check-required')]
        merge.main()
        self.file_at.assert_not_called()
        self.gh.assert_not_called()
        self.assert_no_merge()

    def test_hold_added_during_eligibility_stops_before_review(self):
        self.live = [pr(), pr('name-check-required')]
        merge.main()
        self.gh.assert_not_called()
        self.assert_no_merge()

    def test_hold_added_during_review_stops_before_merge(self):
        self.live = [pr(), pr(), pr('name-check-required')]
        merge.main()
        self.assertEqual(self.gh.call_args.args[:2], ('pr', 'review'))
        self.assert_no_merge()

    def test_head_changed_during_review_stops_before_merge(self):
        self.live = [pr(), pr(), pr(head='b' * 40)]
        merge.main()
        self.assert_no_merge()

    def test_label_state_unavailable_during_final_recheck_stops_merge(self):
        self.live = [pr(), pr(), RuntimeError('synthetic API failure')]
        merge.main()
        self.assert_no_merge()

    def test_hold_removed_currently_clear_pr_can_merge_after_green_guard(self):
        # Listing/event is not authoritative. Current API state has removed the hold.
        self.listing = pr('name-check-required')
        self.live = [pr()]
        merge.main()
        self.run.assert_called_once()

    def test_hold_readded_after_removal_stops_merge(self):
        self.live = [pr(), pr(), pr('name-check-required')]
        merge.main()
        self.assert_no_merge()

    def test_missing_skipped_failed_or_pending_required_guard_cannot_pass(self):
        for guard in [None, {'status': 'completed', 'conclusion': 'skipped'},
                      {'status': 'completed', 'conclusion': 'neutral'},
                      {'status': 'completed', 'conclusion': 'failure'},
                      {'status': 'in_progress', 'conclusion': None}]:
            self.api_reads = 0
            self.runs = [{'name': 'validate', 'status': 'completed', 'conclusion': 'success'}]
            if guard: self.runs.append({'name': 'guard-derived-trees', **guard})
            self.assertIsNotNone(merge.why_not(pr()))
        self.assert_no_merge()

    def test_file_state_unavailable_stops_merge(self):
        self.file_at.side_effect = RuntimeError('could not read file state')
        merge.main()
        self.assert_no_merge()

    def test_existing_approved_guard_is_preserved(self):
        self.file_at.return_value = '---\ntier: 1\n---\nsynthetic'
        self.assertIn('approved skill', merge.why_not(pr()))
        self.assert_no_merge()

    def test_code_pr_cannot_auto_merge_itself(self):
        self.files = [{'filename': '.github/workflows/auto-merge-proven.yml', 'status': 'modified'}]
        self.assertIn('non-skill file', merge.why_not(pr()))
        self.assert_no_merge()


class FileState(unittest.TestCase):
    def test_unavailable_files_fail_closed_including_missing_pr_head(self):
        for ref, absent, error in [('main', False, '(HTTP 404)'), (HEAD, False, '(HTTP 404)'),
                                   ('main', True, '(HTTP 403)'), ('main', True, 'network unavailable')]:
            with self.subTest(ref=ref, absent=absent, error=error), \
                    mock.patch.object(merge.subprocess, 'run', return_value=mock.Mock(returncode=1, stderr=error)), \
                    self.assertRaises(RuntimeError):
                merge.file_at('skills/example/new.md', ref, allow_absent=absent)

    def test_only_confirmed_missing_main_of_added_file_is_allowed(self):
        with mock.patch.object(merge.subprocess, 'run', return_value=mock.Mock(returncode=1, stderr='gh: Not Found (HTTP 404)')):
            self.assertIsNone(merge.file_at('skills/example/new.md', 'main', allow_absent=True))


class GuardWiring(unittest.TestCase):
    def test_single_required_check_producer_and_current_state_on_label_events(self):
        import yaml
        workflows = ROOT / '.github/workflows'
        guard = yaml.safe_load((workflows / 'pr-merge-guard.yml').read_text())
        events = guard.get('on', guard.get(True))['pull_request']['types']
        self.assertTrue({'labeled', 'unlabeled', 'synchronize'} <= set(events))
        job = guard['jobs']['guard-derived-trees']
        self.assertTrue(job['concurrency']['cancel-in-progress'])
        self.assertIn('pull_request.number', job['concurrency']['group'])
        steps = job['steps']
        live = [i for i, step in enumerate(steps) if 'name_check_hold.py' in step.get('run', '')]
        build = next(i for i, step in enumerate(steps) if step.get('name') == 'Prove the bot PR matches a fresh build')
        self.assertEqual(len(live), 2)
        self.assertLess(live[0], build)
        self.assertGreater(live[1], build)
        validate = yaml.safe_load((workflows / 'validate.yml').read_text())
        self.assertNotIn('guard-derived-trees', validate['jobs'])
        self.assertIsNone(validate.get('on', validate.get(True))['pull_request'])
        self.assertTrue((ROOT / '.github/CODEOWNERS').read_text().find('/.github/') >= 0)

    def test_bot_loads_guard_code_only_from_trusted_main(self):
        import yaml
        workflow = yaml.safe_load((ROOT / '.github/workflows/auto-merge-proven.yml').read_text())
        checkout = workflow['jobs']['merge']['steps'][0]
        self.assertEqual(checkout['with']['ref'], 'main')
        self.assertFalse(checkout['with']['persist-credentials'])


if __name__ == '__main__':
    unittest.main()
