"""Retsinformation app-shell and public document transport, entirely offline."""
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest import mock


spec = importlib.util.spec_from_file_location(
    "row_sources_retsinformation",
    Path(__file__).parents[1] / "scripts/check-row-sources.py",
)
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)
URL = "https://www.retsinformation.dk/eli/lta/2026/984"
API = "https://www.retsinformation.dk/api/document/eli/lta/2026/984"
NATIVE = "<article><p>22 pct.</p><p>" + "Ordinary native paragraph. " * 25 + "</p></article>"


def shell(base="/"):
    base_tag = f'<base href="{base}">' if base is not None else ""
    return (
        '<html><head><title>Retsinformation</title>' + base_tag
        + '<script src="/static/js/main.0123abcd.js"></script></head>'
        + '<body><noscript>You need to enable JavaScript to run this app.</noscript>'
        + '<div id="root" data-layout="' + "layout metadata " * 40
        + '"></div></body></html>'
    ).encode()


def response(raw, status=200, returncode=0):
    return SimpleNamespace(stdout=raw + f"\n{status}".encode(), returncode=returncode)


def document(**changes):
    record = {
        "id": 123,
        "accessionNumber": "synthetic-document",
        "title": "Synthetic document",
        "metadata": [
            {"displayName": "Forskriftens nummer", "displayValue": "984"},
            {"displayName": "År for udstedelse", "displayValue": "2026"},
            {"displayName": "Offentliggjort i (publiceringsmedie)", "displayValue": "Lovtidende A"},
            {"displayName": "Accession", "displayValue": "synthetic-document"},
        ],
        "documentHtml": NATIVE,
    }
    record.update(changes)
    return record


def api_response(records, status=200, returncode=0):
    return response(json.dumps(records).encode(), status, returncode)


class RetsinformationReader(unittest.TestCase):
    def setUp(self):
        rs._cache.clear()

    def test_original_denial_never_requests_backing_api(self):
        for status in [403, 302]:
            with self.subTest(status=status):
                rs._cache.clear()
                with mock.patch.object(rs.subprocess, "run", return_value=response(shell(), status)) as run:
                    self.assertIsNone(rs.fetch(URL))
                    self.assertEqual(run.call_count, 1)
                    self.assertNotIn("-sL", run.call_args.args[0])

    def test_original_transport_failure_never_requests_backing_api(self):
        with mock.patch.object(rs.subprocess, "run", return_value=response(shell(), returncode=28)) as run:
            self.assertIsNone(rs.fetch(URL))
            self.assertEqual(run.call_count, 1)

    def test_missing_or_wrong_base_is_not_readable_attribute_evidence(self):
        for base in [None, "/other/", "https://other.example/"]:
            with self.subTest(base=base):
                rs._cache.clear()
                with mock.patch.object(rs.subprocess, "run", return_value=response(shell(base))) as run:
                    self.assertIsNone(rs.fetch(URL))
                    self.assertEqual(run.call_count, 1)

    def test_matching_native_document_and_observed_read_contract(self):
        with mock.patch.object(rs.subprocess, "run", side_effect=[response(shell()), api_response([document()])]) as run:
            text = rs.fetch(URL)
            self.assertIn("22 pct.", text)
            self.assertNotIn("synthetic-document", text)
            self.assertEqual(run.call_count, 2)
            original, backing = [call.args[0] for call in run.call_args_list]
            self.assertEqual(original[-1], URL)
            self.assertEqual(backing[-1], API)
            self.assertIn('{"isRawHtml":false}', backing)
            self.assertIn("Accept: application/json", backing)
            self.assertIn("Content-Type: application/json", backing)
            self.assertIn("Mozilla/5.0 (OpenAccountants figure check)", backing)
            self.assertNotIn("-sL", backing)

    def test_original_challenge_never_requests_backing_api(self):
        challenged = shell().replace(b"<body>", b"<body>Request Rejected: access denied.")
        with mock.patch.object(rs.subprocess, "run", return_value=response(challenged)) as run:
            self.assertIsNone(rs.fetch(URL))
            self.assertEqual(run.call_count, 1)

    def test_unrecognized_extra_shell_text_never_requests_backing_api(self):
        raw = shell().replace(b"<body>", b"<body>Unrecognized interstitial.")
        with mock.patch.object(rs.subprocess, "run", return_value=response(raw)) as run:
            self.assertIsNone(rs.fetch(URL))
            self.assertEqual(run.call_count, 1)

    def test_missing_actual_app_markers_never_requests_backing_api(self):
        for raw in [shell().replace(b"main.0123abcd.js", b"other.js"),
                    shell().replace(b'src="/static/js/main.0123abcd.js"', b"src"),
                    shell().replace(b"<title>Retsinformation</title>", b"<title>Other</title>")]:
            with self.subTest(raw=raw[:80]):
                rs._cache.clear()
                with mock.patch.object(rs.subprocess, "run", return_value=response(raw)) as run:
                    self.assertIsNone(rs.fetch(URL))
                    self.assertEqual(run.call_count, 1)

    def test_backing_denial_or_transport_failure_is_not_retried(self):
        for api in [api_response([document()], 403), api_response([document()], 302),
                    api_response([document()], returncode=28)]:
            with self.subTest(api_status=api.stdout[-3:], returncode=api.returncode):
                rs._cache.clear()
                with mock.patch.object(rs.subprocess, "run", side_effect=[response(shell()), api]) as run:
                    self.assertIsNone(rs.fetch(URL))
                    self.assertIsNone(rs.fetch(URL))
                    self.assertEqual(run.call_count, 2)

    def test_invalid_or_multiple_document_envelope_fails_closed(self):
        for raw in [b"not JSON", b"{}", b"[]", json.dumps([document(), document()]).encode()]:
            with self.subTest(raw=raw[:30]):
                rs._cache.clear()
                with mock.patch.object(rs.subprocess, "run", side_effect=[response(shell()), response(raw)]):
                    self.assertIsNone(rs.fetch(URL))

    def test_identity_is_exact_metadata_not_arbitrary_title_digits(self):
        for field, wrong in [("Forskriftens nummer", "16"), ("År for udstedelse", "2025"),
                             ("Offentliggjort i (publiceringsmedie)", "Lovtidende B"),
                             ("Accession", "different-document")]:
            record = document(title="A misleading 2026/984 title")
            next(item for item in record["metadata"] if item["displayName"] == field)["displayValue"] = wrong
            with self.subTest(field=field):
                rs._cache.clear()
                with mock.patch.object(rs.subprocess, "run", side_effect=[response(shell()), api_response([record])]):
                    self.assertIsNone(rs.fetch(URL))

    def test_missing_or_duplicate_identity_metadata_fails_closed(self):
        record = document()
        for metadata in [None, {}, record["metadata"][:-1],
                         record["metadata"] + [record["metadata"][0]],
                         [{"displayName": "Forskriftens nummer", "displayValue": 984}]]:
            with self.subTest(metadata=metadata):
                rs._cache.clear()
                with mock.patch.object(rs.subprocess, "run", side_effect=[response(shell()), api_response([document(metadata=metadata)])]):
                    self.assertIsNone(rs.fetch(URL))

    def test_invalid_document_id_or_absent_native_field_fails_closed(self):
        for changes in [{"id": -1}, {"id": True}, {"documentHtml": None}, {"documentHtml": ""},
                        {"documentHtml": "<p>Too short</p>"}]:
            with self.subTest(changes=changes):
                rs._cache.clear()
                with mock.patch.object(rs.subprocess, "run", side_effect=[response(shell()), api_response([document(**changes)])]):
                    self.assertIsNone(rs.fetch(URL))

    def test_attributes_only_or_js_shell_native_field_is_unreadable(self):
        for raw in [shell(), b'<div data-values="' + b"22% " * 200 + b'"></div>',
                    b"<p>You need to enable JavaScript to run this app.</p>" * 20]:
            with self.subTest(raw=raw[:50]):
                rs._cache.clear()
                with mock.patch.object(rs.subprocess, "run", side_effect=[response(shell()), api_response([document(documentHtml=raw.decode())])]):
                    self.assertIsNone(rs.fetch(URL))

    def test_backing_challenge_or_subprocess_exception_fails_closed(self):
        for backing in [api_response([document(documentHtml="<p>Request Rejected. " + "interstitial " * 50 + "</p>")]),
                        OSError("offline transport failure")]:
            with self.subTest(backing=type(backing).__name__):
                rs._cache.clear()
                with mock.patch.object(rs.subprocess, "run", side_effect=[response(shell()), backing]) as run:
                    self.assertIsNone(rs.fetch(URL))
                    self.assertEqual(run.call_count, 2)

    def test_original_subprocess_exception_does_not_attempt_api(self):
        with mock.patch.object(rs.subprocess, "run", side_effect=OSError("offline transport failure")) as run:
            self.assertIsNone(rs.fetch(URL))
            self.assertEqual(run.call_count, 1)

    def test_metadata_or_script_numbers_cannot_prove_a_rate(self):
        record = document(documentHtml="<p>" + "Ordinary native paragraph. " * 25 + "</p><script>22</script>")
        record["metadata"].append({"displayName": "Unrelated rate", "displayValue": "22%"})
        with mock.patch.object(rs.subprocess, "run", side_effect=[response(shell()), api_response([record])]):
            n, misses, unreadable = rs.check_text(f"| Rate | 22% | {URL} |")
            self.assertEqual((n, len(misses), unreadable), (1, 1, []))

    def test_noncanonical_rets_shell_does_not_guess_an_api_route(self):
        for url in ["https://www.retsinformation.dk/other", URL + "?unrecognized=1"]:
            with self.subTest(url=url):
                with mock.patch.object(rs.subprocess, "run", return_value=response(shell())) as run:
                    self.assertIsNone(rs.fetch(url))
                    self.assertEqual(run.call_count, 1)

    def test_non_rets_source_keeps_the_existing_reader(self):
        with mock.patch.object(rs.subprocess, "run", return_value=response(NATIVE.encode())) as run:
            self.assertIn("22 pct.", rs.fetch("https://tax.example.gov/law"))
            self.assertEqual(run.call_count, 1)


if __name__ == "__main__":
    unittest.main()
