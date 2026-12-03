"""Issue regressions use synthetic source text and mocked transport only."""
import importlib.util
from pathlib import Path
import unittest
from unittest import mock

spec = importlib.util.spec_from_file_location('row_sources_reliability', Path(__file__).parents[1] / 'scripts/check-row-sources.py')
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)
URL = 'https://tax.example.gov/rates'


def row(figure):
    return f'| Rate | {figure} | [law]({URL}) |'


class FigureReaderReliability(unittest.TestCase):
    def test_albanian_printed_money_scales(self):
        for text, value in [
                ('me të ardhura bruto deri 14 milionë lekë në vit', 14_000_000),
                ('1 milion lek', 1_000_000), ('27 milione leke', 27_000_000),
                ('2 miliardë lekë', 2_000_000_000), ('3 miliard lekë', 3_000_000_000),
                ('4 miliarde leke', 4_000_000_000), ('125 milionë lekë', 125_000_000),
                ('14\nMILIONË\u00a0LEKË', 14_000_000)]:
            with self.subTest(text=text):
                self.assertEqual(rs.albanian_money_values_and_text(text)[0], {value})
                self.assertEqual(rs.check_text(row(f'{value:,}'), lambda _: text), (1, [], []))
                for wrong in [value - 1, value + 1, value * 10]:
                    self.assertFalse(rs.found(f'{wrong:,}', rs.page_values(text)))

    def test_albanian_scale_coefficients_do_not_become_bare_rates(self):
        text = '14 milionë lekë'
        self.assertFalse(rs.found('14%', rs.page_values(text)))
        self.assertTrue(rs.found('14%', rs.page_values(text + '; norma 14%')))
        self.assertFalse(rs.found('14,000,000', rs.page_values('14 miliardë lekë')))

    def test_albanian_money_rejects_complete_malformed_runs(self):
        for text in [
                '0 milionë lekë', '014 milionë lekë', '14.5 milionë lekë',
                '14,5 milionë lekë', '1,000 milionë lekë', '1.000 milionë lekë',
                '-14 milionë lekë', '+14 milionë lekë', 'minus 14 milionë lekë',
                '- 14 milionë lekë', '−14 milionë lekë', '1 , 14 milionë lekë',
                '1 . 14 milionë lekë', '1- 14 milionë lekë',
                '1. 14 milionë lekë', '1, 14 milionë lekë',
                '1+ 14 milionë lekë', '1− 14 milionë lekë',
                '1 -14 milionë lekë', '1 .14 milionë lekë',
                '1,14 milionë lekë', '1-14 milionë lekë',
                'njëzetepesë 14 milionë lekë',
                'negativ 14 milionë lekë', 'një 14 milionë lekë', 'dy 14 milionë lekë',
                'njëqind 14 milionë lekë', 'dyqind 14 milionë lekë',
                'shtatëqind e 14 milionë lekë', '1 14 milionë lekë',
                '1 miliard 14 milionë lekë', '14 milionë 5 lekë',
                '14 milionë milionë lekë', 'një miliard e 14 milionë lekë',
                '14 bilionë lekë', '14 trilionë lekë', '14-milionë lekë',
                '14 / 14 milionë lekë', '1/14 milionë lekë',
                '14% milionë lekë', '14 milionë% lekë',
                '$14 milionë lekë', '€14 milionë lekë', '$ 14 milionë lekë',
                'USD 14 milionë lekë', '14 milionë dollarë', '14 milionë lekë%',
                '14 milionë njerëz', '14 milionë', '14 milionë lekë5',
                '14 milionë lekësh', 'x14 milionë lekë', '14 milionëlekë',
                '1٤ milionë lekë', '9' * 5000 + ' milionë lekë', 'qind ' * 12 + 'invalid']:
            with self.subTest(text=text):
                self.assertEqual(rs.albanian_money_values_and_text(text)[0], set())
                self.assertFalse(rs.found('14,000,000', rs.page_values(text)))

    def test_albanian_invalid_run_does_not_hide_independent_following_money(self):
        text = '1 miliard 14 milionë lekë; por 7 milionë lekë dhe norma 3.4%'
        values = rs.page_values(text)
        self.assertFalse(rs.found('14,000,000', values))
        self.assertTrue(rs.found('7,000,000', values))
        self.assertTrue(rs.found('3.4%', values))

    def test_albanian_boundary_contexts_preserve_independent_amounts(self):
        for prefix in ['deri ', 'gjithsej ', 'për ', 'njoftimi: ', 'njoftimi — ',
                       'njoftimi, ', 'njoftimi. ',
                       '1 , njoftimi: ', '1 . njoftimi: ', '1- njoftimi: ',
                       '1. shuma: ', 'njëzetepesë raste; ']:
            with self.subTest(prefix=prefix):
                text = prefix + '14 milionë lekë'
                self.assertEqual(rs.albanian_money_values_and_text(text)[0], {14_000_000})
        for invalid in ['- 14 milionë lekë', '−14 milionë lekë',
                        '1 , 14 milionë lekë', 'njëzetepesë 14 milionë lekë',
                        '1 . 14 milionë lekë', '1- 14 milionë lekë']:
            with self.subTest(invalid=invalid):
                text = invalid + '; por 7 milionë lekë dhe norma 3.4%'
                self.assertEqual(rs.albanian_money_values_and_text(text)[0], {7_000_000})
                self.assertTrue(rs.found('3.4%', rs.page_values(text)))

    def test_french_decimal_comma_is_one_rate_not_a_suffix(self):
        for english, french in [('7.87%', '7,87%'), ('4.72%', '4,72%'), ('21.59%', '21,59%'),
                                ('8.64%', '8,64%'), ('12.95%', '12,95%'), ('1.29%', '1,29%')]:
            with self.subTest(french=french):
                self.assertEqual(rs.figures(row(f'{english}; quotation {french}')), [english, french])
                self.assertEqual(rs.check_text(row(f'{english}; quotation {french}'), lambda _: french), (1, [], []))
                self.assertTrue(rs.found(french, rs.page_values(french)))
                self.assertFalse(rs.found(french.split(',')[1], rs.page_values(french)))
        self.assertEqual(rs.figures(row('0,25%')), ['0,25%'])
        self.assertEqual(rs.figures(row('wrong 87%')), ['87%'])
        self.assertEqual(len(rs.check_text(row('87%'), lambda _: '7,87%')[1]), 1)

    def test_pdf_constants_keep_cents_and_all_adjacent_constants(self):
        text = '+ 0 00 7 455 70 17 571 30 23 114 10'
        self.assertEqual(rs.spaced_cent_values(text), {0, 7455.70, 17571.30, 23114.10})
        for amount in ['7,455.70', '17,571.30', '23,114.10']:
            with self.subTest(amount=amount):
                self.assertEqual(rs.check_text(row(amount), lambda _: text), (1, [], []))
        for separator in [' ', '\u00a0', '\u202f', '\u2009']:
            self.assertIn(7455.70, rs.page_values(separator.join(['7', '455', '70'])))
        for wrong in ['7,455.71', '74,557.00', '17,571.31', '23,114.11']:
            self.assertFalse(rs.found(wrong, rs.page_values(text)))

    def test_spaced_cents_do_not_join_lines_columns_or_malformed_runs(self):
        for text in ['7 455\n70', '7 455  70', '1 7 455 70', '7 45 70', '7 455 700',
                     '07 455 70', '7 455 70 1234', '7 455 70 1', '7 455.70']:
            with self.subTest(text=text):
                self.assertEqual(rs.spaced_cent_values(text), set())

    def test_spanish_compound_word_money(self):
        for text, value in [('cuatro millones de euros', 4_000_000), ('ocho millones de euros', 8_000_000),
                            ('once millones cuatrocientos mil euros', 11_400_000),
                            ('veintidós millones ochocientos mil euros', 22_800_000),
                            ('el millón de euros', 1_000_000), ('dos millones de euros', 2_000_000),
                            ('dos millones ochocientos cincuenta mil euros', 2_850_000),
                            ('cinco millones setecientos mil euros', 5_700_000)]:
            with self.subTest(text=text):
                self.assertEqual(rs.spanish_money_values(text), {value})
                self.assertEqual(rs.check_text(row(f'{value:,}'), lambda _: text), (1, [], []))
                self.assertFalse(rs.found(f'{value + 1:,}', rs.page_values(text)))

    def test_spanish_unsupported_or_malformed_full_runs_never_match_suffix(self):
        for text in ['cuatro millones de personas', 'artículo cuatro millones de euros',
                     'mil cuatro millones de euros', 'un billón cuatro millones de euros',
                     'menos cuatro millones de euros', 'cero cuatro millones de euros',
                     'cuatro millones cuatro millones de euros', 'cuatro millones punto cinco euros',
                     'cuatro millones mil mil euros', '4 cuatro millones de euros',
                     'cuatro millonesima de euros', 'cuatro-millones de euros',
                     'cuatro millon de euros', 'un millones de euros', 'mil, cuatro millones de euros']:
            with self.subTest(text=text):
                self.assertEqual(rs.spanish_money_values(text), set())
        self.assertFalse(rs.found('4,000,000', rs.page_values('cuatrocientos millones de euros')))

    def test_radware_200_challenge_is_unavailable_for_matching_and_missing_figures(self):
        raw = (b'<title>Radware Page</title><p>Verifying your browser before proceeding...</p>'
               + b'Synthetic challenge 25%. ' * 30 + b'\n200')
        for figure in ['25%', '1,850', '$35,000']:
            with self.subTest(figure=figure), mock.patch.dict(rs._cache, {}, clear=True), \
                    mock.patch.object(rs.subprocess, 'run', return_value=mock.Mock(stdout=raw)) as fetch:
                n, misses, unavailable = rs.check_text(row(figure))
                self.assertEqual((n, misses, len(unavailable)), (1, [], 1))
                rs.fetch(URL)
                self.assertEqual(fetch.call_count, 1)  # unavailable response stays cached

    def test_radware_words_in_ordinary_page_do_not_hide_wrong_figures(self):
        for raw in [b'<title>Tax guidance</title>Verifying your browser before proceeding. Radware Page.',
                    b'<title>Radware Page</title>Ordinary legal provision.']:
            raw += b'The rate is 24%. ' * 40 + b'\n200'
            with mock.patch.dict(rs._cache, {}, clear=True), \
                    mock.patch.object(rs.subprocess, 'run', return_value=mock.Mock(stdout=raw)):
                n, misses, unavailable = rs.check_text(row('25%'))
                self.assertEqual((n, len(misses), unavailable), (1, 1, []))

    def test_quoted_german_numeric_percent_already_matches(self):
        self.assertEqual(rs.check_text(row('5%'), lambda _: '5 vom Hundert des Bruttobetrags'), (1, [], []))
        self.assertEqual(len(rs.check_text(row('15%'), lambda _: '5 vom Hundert des Bruttobetrags')[1]), 1)

    def test_derived_boundary_is_not_invented_from_a_base(self):
        self.assertEqual(len(rs.check_text(row('52,886.01'), lambda _: '52,886')[1]), 1)
        self.assertEqual(rs.check_text(row('52,886.01 (derived: add one cent to 52,886)'), lambda _: '52,886'), (1, [], []))
