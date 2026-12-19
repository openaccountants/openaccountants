"""LeyChile regressions use synthetic documents and offline transport only."""
import importlib.util
import http.client
import io
import json
from pathlib import Path
import subprocess
import unittest
import urllib.error
import urllib.parse
from unittest import mock


spec = importlib.util.spec_from_file_location(
    'row_sources_leychile', Path(__file__).parents[1] / 'scripts/check-row-sources.py')
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)

URL = 'https://www.bcn.cl/leychile/navegar?idNorma=12345'
SHELL = (
    '<html><head><title>Ley Chile - Biblioteca del Congreso Nacional</title>'
    '<base href="/leychile/"><meta content="' + '$35,000 35% padding ' * 40 + '">'
    '<script src="main.0123456789abcdef.bundle.js"></script></head><body>'
    '<app-root><div id="_load_">Este proceso demora demasiado, es probable que '
    'su conexión esté muy lenta o que su navegador no sea compatible con nuestra '
    'aplicación.</div></app-root></body></html>'
).encode()


def curl_result(raw, status=200, returncode=0):
    return subprocess.CompletedProcess([], returncode,
                                       raw + b'\n' + str(status).encode(), b'')


NATIVE = ('<div><p>Artículo 1. La tasa de esta norma ficticia es ocho por ciento. '
          + 'Este párrafo sintético representa contenido normativo de prueba. ' * 9 + '</p></div>')


def document():
    return {
        'metadatos': {
            'id_norma': '12345', 'tipo_version': '2',
            'titulo_norma': 'Metadata only: $35,000 and 35%',
            'fecha_version': '1974-12-31',
            'vigencia': {'inicio_vigencia': '2026-11-01', 'fin_vigencia': '2026-12-31'},
            'vigencias': [{'desde': '2026-11-01', 'hasta': '2026-12-31', 'tipo_version': '2'}],
        },
        'html': [{'i': 987654, 't': '<div>Documento sintético.</div>',
                  'h': [{'i': 987655, 't': NATIVE}]}],
    }


def encoded(obj):
    return json.dumps(obj, ensure_ascii=False).encode()


class Response:
    def __init__(self, body=b'', status=200, error=None):
        self.body, self.status, self.error = body, status, error

    def read(self):
        if self.error:
            raise self.error
        return self.body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass


class LeyChileReader(unittest.TestCase):
    def setUp(self):
        rs._cache.clear()

    def test_lawless_shell_is_not_readable_when_native_transport_unavailable(self):
        with mock.patch.object(rs.subprocess, 'run', return_value=curl_result(SHELL)), \
                mock.patch('urllib.request.build_opener', side_effect=OSError('offline')):
            self.assertIsNone(rs.fetch(URL))

    def test_nonzero_curl_cannot_admit_partial_http200_body(self):
        body = ('<p>Visible tax rate 35%; amount $35,000. ' + 'ordinary prose ' * 60 + '</p>').encode()
        with mock.patch.object(rs.subprocess, 'run', return_value=curl_result(body, returncode=28)):
            self.assertIsNone(rs.fetch('https://tax.example.gov/rates'))

    def flow(self, obj=None, url=URL, responses=None, shell=SHELL, status=200, returncode=0):
        opener = mock.Mock()
        opener.open.side_effect = (responses if responses is not None else
                                    [Response(status=204), Response(encoded(obj if obj is not None else document()))])
        with mock.patch.object(rs.subprocess, 'run', return_value=curl_result(shell, status, returncode)) as curl, \
                mock.patch('urllib.request.build_opener', return_value=opener) as build:
            text = rs.fetch(url)
        return text, opener, build, curl

    def test_actual_anonymous_contract_returns_ordered_native_only(self):
        text, opener, build, curl = self.flow()
        self.assertIn('Documento sintético.', text)
        self.assertIn('Artículo 1.', text)
        self.assertLess(text.index('Documento sintético.'), text.index('Artículo 1.'))
        self.assertTrue(rs.found('8%', rs.page_values(text)))
        for wrong in ['35%', '$35,000', '$987,654', '$987,655']:
            self.assertFalse(rs.found(wrong, rs.page_values(text)), wrong)
        self.assertNotIn('Metadata only', text)
        self.assertEqual(opener.open.call_count, 2)
        session, native = [call.args[0] for call in opener.open.call_args_list]
        self.assertEqual(session.get_method(), 'POST')
        self.assertIsNone(session.data)
        self.assertEqual(session.full_url, 'https://nuevo.leychile.cl/servicios/Navegar/sesion-web')
        self.assertEqual(native.get_method(), 'GET')
        self.assertEqual(native.full_url, 'https://nuevo.leychile.cl/servicios/Navegar/get_norma_json?'
                         'idNorma=12345&idVersion=&idLey=&tipoVersion=&cve=&agrupa_partes=1&r=')
        for request in (session, native):
            self.assertFalse(request.has_header('Authorization'))
            self.assertFalse(request.has_header('Cookie'))
            self.assertEqual(request.get_header('Origin'), 'https://www.bcn.cl')
        self.assertEqual(build.call_count, 1)
        self.assertEqual(curl.call_count, 1)
        self.assertIn('-s', curl.call_args.args[0])
        self.assertNotIn('-sL', curl.call_args.args[0])
        # Same URL is cached; no second session or document request.
        with mock.patch.object(rs.subprocess, 'run') as again:
            self.assertEqual(rs.fetch(URL), text)
        again.assert_not_called()

    def test_explicit_date_is_forwarded_and_checked_against_selected_vigencia(self):
        url = URL + '&idVersion=2026-12-05'
        text, opener, _, _ = self.flow(url=url)
        self.assertTrue(text)
        query = urllib.parse.parse_qs(opener.open.call_args.args[0].full_url.split('?', 1)[1],
                                      keep_blank_values=True)
        self.assertEqual(query['idVersion'], ['2026-12-05'])
        self.assertTrue(rs.leychile_document_text(url, encoded(document())))
        for wrong in ['2026-10-31', '2027-01-01', '1974-12-31']:
            self.assertFalse(rs.leychile_document_text(URL + '&idVersion=' + wrong,
                                                     encoded(document())))

    def test_default_never_silently_selects_a_historical_or_deferred_version(self):
        for version in ['0', '1', '7']:
            obj = document()
            obj['metadatos']['tipo_version'] = version
            obj['metadatos']['vigencias'][0]['tipo_version'] = version
            self.assertFalse(rs.leychile_document_text(URL, encoded(obj)))
        obj = document()
        obj['metadatos']['tipo_version'] = '7'
        obj['metadatos']['vigencia'] = {'inicio_vigencia': '2029-01-01', 'fin_vigencia': ''}
        obj['metadatos']['vigencias'] = [{'desde': '2029-01-01', 'hasta': '', 'tipo_version': '7'}]
        self.assertTrue(rs.leychile_document_text(URL + '&idVersion=2029-02-01', encoded(obj)))

    def test_wrong_missing_or_ambiguous_identity_and_version_metadata_rejected(self):
        variants = []
        for value in ['54321', 12345, True, None]:
            obj = document(); obj['metadatos']['id_norma'] = value; variants.append(obj)
        for key in ['id_norma', 'vigencia', 'vigencias', 'tipo_version']:
            obj = document(); del obj['metadatos'][key]; variants.append(obj)
        obj = document(); obj['metadatos']['vigencias'] *= 2; variants.append(obj)
        obj = document(); obj['metadatos']['vigencias'][0]['desde'] = '2025-01-01'; variants.append(obj)
        for start, end in [('2026-02-30', ''), ('20261101', ''), ('2026-11-01', '2026-01-01'),
                           ('2026-11-01', None), ('2026-11-01', False)]:
            obj = document()
            obj['metadatos']['vigencia'] = {'inicio_vigencia': start, 'fin_vigencia': end}
            obj['metadatos']['vigencias'][0].update(desde=start, hasta=end)
            variants.append(obj)
        for obj in variants:
            with self.subTest(metadata=obj['metadatos']):
                self.assertFalse(rs.leychile_document_text(URL, encoded(obj)))

    def test_malformed_truncated_duplicate_and_nonfinite_json_rejected(self):
        for raw in [b'{', b'[]', b'null', b'\xff', b'{"metadatos":{},"metadatos":{}}',
                    b'{"x":NaN}', encoded(document())[:-9]]:
            with self.subTest(raw=raw[:60]):
                self.assertFalse(rs.leychile_document_text(URL, raw))

    def test_metadata_attributes_and_scripts_cannot_supply_missing_native_figures(self):
        variants = []
        for content in ['', '<div data-rate="35%">Only a title.</div>',
                        '<script>"Artículo 1. 35%"</script>' * 30,
                        SHELL.decode(), '<div>Artículo 1. Verify you are human.</div>' * 30,
                        '<div>Artículo 1. Unclosed ' + 'text ' * 100,
                        '<div><span>Artículo 1. Bad nesting.</div></span>' * 30]:
            obj = document(); obj['html'] = [{'i': 1, 't': content}]; variants.append(obj)
        obj = document(); del obj['html']; variants.append(obj)
        obj = document(); obj['html'] = {'t': NATIVE}; variants.append(obj)
        obj = document(); obj['codigo'] = 'SESION_WEB_REQUERIDA'; variants.append(obj)
        for obj in variants:
            with self.subTest(content=str(obj.get('html'))[:90]):
                self.assertFalse(rs.leychile_document_text(URL, encoded(obj)))
        obj = document()
        obj['html'][0]['h'][0]['t'] = NATIVE.replace('<div>', '<div data-rate="35%">')
        text = rs.leychile_document_text(URL, encoded(obj))
        self.assertTrue(text)
        self.assertFalse(rs.found('35%', rs.page_values(text)))

    def test_invalid_native_tree_shapes_or_duplicates_fail_closed(self):
        for mutate in [lambda o: o['html'][0].update(i='1'),
                       lambda o: o['html'][0].update(i=True),
                       lambda o: o['html'][0].update(t=None),
                       lambda o: o['html'][0].update(h={}),
                       lambda o: o['html'][0]['h'][0].update(i=987654)]:
            obj = document(); mutate(obj)
            self.assertFalse(rs.leychile_document_text(URL, encoded(obj)))

    def test_invalid_url_selectors_are_not_silently_dropped(self):
        for url in [URL + '&idNorma=6789', URL + '&idParte=10', URL + '&r=unknown',
                    URL + '&idVersion=2026-02-30', URL + '#idVersion=2025-01-01',
                    URL.replace('12345', '012345'), URL.replace('12345', '-12345'),
                    URL.replace('www.bcn.cl', 'other.example')]:
            self.assertFalse(rs.leychile_document_text(url, encoded(document())), url)

    def test_unsupported_navigation_urls_fail_closed_without_normalizing_or_redirecting(self):
        for url in [URL.replace('/navegar?', '/navegar/?'), URL.replace('https:', 'http:')]:
            with self.subTest(url=url):
                rs._cache.clear()
                text, opener, build, curl = self.flow(url=url)
                self.assertIsNone(text)
                self.assertEqual(rs.check_text(f'| Rate | 35% | {url} |'),
                                 (1, [], [([url], f'| Rate | 35% | {url} |')]))
                build.assert_not_called()
                opener.open.assert_not_called()
                self.assertEqual(curl.call_count, 1)
                self.assertEqual(curl.call_args.args[0][-1], url)
                self.assertIn('-s', curl.call_args.args[0])
                self.assertNotIn('-sL', curl.call_args.args[0])

    def test_http_error_resource_is_closed_without_reading_or_retrying_in_both_phases(self):
        for phase in ('session', 'document'):
            with self.subTest(phase=phase):
                rs._cache.clear()
                body = io.BytesIO(b'Forbidden: not native law 35%')
                error = urllib.error.HTTPError('https://example.test', 403, 'Forbidden', {}, body)
                self.addCleanup(error.close)
                responses = [error] if phase == 'session' else [Response(status=204), error]
                with mock.patch.object(body, 'read', side_effect=AssertionError('error body read')) as read:
                    text, opener, _, _ = self.flow(responses=responses)
                self.assertIsNone(text)
                self.assertTrue(body.closed)
                read.assert_not_called()
                self.assertEqual(opener.open.call_count, 1 if phase == 'session' else 2)

    def test_original_failure_or_partial_transport_never_starts_anonymous_flow(self):
        for status, returncode in [(403, 0), (429, 0), (302, 0), (200, 28), (200, 56)]:
            rs._cache.clear()
            text, opener, build, _ = self.flow(status=status, returncode=returncode)
            self.assertIsNone(text)
            build.assert_not_called()
            opener.open.assert_not_called()

    def test_missing_wrong_or_duplicate_app_markers_never_start_anonymous_flow(self):
        for shell in [SHELL.replace(b'<base href="/leychile/">', b''),
                      SHELL.replace(b'/leychile/', b'/other/', 1),
                      SHELL.replace(b'<base href="/leychile/">', b'<base href="/leychile/">' * 2),
                      SHELL.replace(b'main.0123456789abcdef.bundle.js', b'other.js'),
                      SHELL.replace(b'Este proceso', b'Verify you are human. Este proceso')]:
            rs._cache.clear()
            text, _, build, _ = self.flow(shell=shell)
            self.assertIsNone(text)
            build.assert_not_called()

    def test_session_failure_redirect_or_challenge_has_no_document_or_retry(self):
        for first in [urllib.error.HTTPError('https://example.test', 403, 'Forbidden', {}, None),
                      OSError('transport'), Response(status=302),
                      Response(b'{"challenge":"captcha"}', 200),
                      Response(status=204, error=http.client.IncompleteRead(b'', 10))]:
            rs._cache.clear()
            text, opener, _, _ = self.flow(responses=[first])
            self.assertIsNone(text)
            self.assertEqual(opener.open.call_count, 1)
        self.assertIsNone(rs.LeyChileNoRedirect().redirect_request(None, None, 302, '', {}, 'https://other.test'))

    def test_document_failure_wrong_law_or_truncation_has_no_fallback(self):
        wrong = document(); wrong['metadatos']['id_norma'] = '54321'
        for second in [urllib.error.HTTPError('https://example.test', 403, 'Forbidden', {}, None),
                       Response(status=403), Response(status=302), OSError('transport'),
                       Response(encoded(wrong)), Response(b'{'),
                       Response(error=http.client.IncompleteRead(b'partial', 100))]:
            rs._cache.clear()
            text, opener, _, _ = self.flow(responses=[Response(status=204), second])
            self.assertIsNone(text)
            self.assertEqual(opener.open.call_count, 2)

    def test_unavailable_shell_is_unreadable_not_a_metadata_numeric_pass(self):
        with mock.patch.object(rs.subprocess, 'run', return_value=curl_result(SHELL)), \
                mock.patch('urllib.request.build_opener', side_effect=OSError('offline')):
            n, misses, unreadable = rs.check_text(f'| Rate | 35% | {URL} |')
        self.assertEqual((n, misses, len(unreadable)), (1, [], 1))

    def test_unrelated_readable_html_and_failure_behavior(self):
        url = 'https://tax.example.gov/rates'
        raw = ('<p>Ordinary source rate 35%. ' + 'ordinary prose ' * 60 + '</p>').encode()
        with mock.patch.object(rs.subprocess, 'run', return_value=curl_result(raw)), \
                mock.patch('urllib.request.build_opener') as build:
            text = rs.fetch(url)
        build.assert_not_called()
        self.assertTrue(rs.found('35%', rs.page_values(text)))
        rs._cache.clear()
        with mock.patch.object(rs.subprocess, 'run', side_effect=OSError('curl unavailable')):
            self.assertIsNone(rs.fetch(url))


if __name__ == '__main__':
    unittest.main()
