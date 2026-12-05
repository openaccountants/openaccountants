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

    def test_albanian_digit_word_runs_cannot_restart_at_a_coefficient(self):
        for prefix in ['1e3', '1e', '1USD', '1E+3', '1e-3', '1EUR',
                       '1abc', '1_000', 'njëqindepesë', 'njeqindepese',
                       'dyqindenjë', 'treqindepesë']:
            with self.subTest(prefix=prefix):
                text = prefix + ' 14 milionë lekë'
                self.assertEqual(rs.albanian_money_values_and_text(text)[0], set())
                self.assertFalse(rs.found('14,000,000', rs.page_values(text)))
                following = rs.page_values(text + '; por 7 milionë lekë dhe norma 3.4%')
                self.assertFalse(rs.found('14,000,000', following))
                self.assertTrue(rs.found('7,000,000', following))
                self.assertTrue(rs.found('3.4%', following))

    def test_albanian_numeric_prefixes_do_not_hide_separate_narrative(self):
        for prefix in ['deri ', '1e3 raste; deri ', '1e njoftimi: ',
                       '1USD pagesë; deri ', 'njëqindepesë raste; ',
                       'njeqindepese raste; ', '2026 njoftimi: ']:
            with self.subTest(prefix=prefix):
                text = prefix + '14 milionë lekë'
                self.assertEqual(rs.albanian_money_values_and_text(text)[0], {14_000_000})
                self.assertTrue(rs.found('14,000,000', rs.page_values(text)))

    def test_albanian_money_preserves_current_rate_provenance(self):
        text = ('14 milionë lekë; tasa cero coma cinco por ciento; '
                '12,5 Millionen Euro')
        values = rs.page_values(text)
        self.assertIsInstance(values, rs.PageValues)
        for figure in ['14,000,000', '12,500,000', '0.5%']:
            self.assertTrue(rs.found(figure, values))
        for wrong in ['14%', '50%', '1431.5%']:
            self.assertFalse(rs.found(wrong, values))
        self.assertNotIn(0.5, values.ratio_values)
        values = rs.page_values(text + '; one-half of the benefits')
        self.assertTrue(rs.found('50%', values))
        self.assertFalse(rs.found('$50', values))
        self.assertFalse(rs.found('5000%', values))

    def test_spanish_decimal_word_percentages(self):
        samples = [('uno punto setenta y cinco por ciento', '1.75%'),
                   ('cero punto seiscientos veinticinco por ciento', '0.625%'),
                   ('uno punto ciento veinticinco por ciento', '1.125%'),
                   ('cero punto setenta por ciento', '0.70%'),
                   ('cero punto veinticinco por ciento', '0.25%'),
                   ('uno punto cero cinco por ciento', '1.05%'),
                   ('cero punto trescientos setenta y cinco por ciento', '0.375%'),
                   ('cero coma veinticinco por ciento', '0.25%'),
                   ('La cuota: UNO PUNTO CERO CINCO POR CIENTO.', '1.05%'),
                   ('uno punto cero cero cinco por ciento', '1.005%'),
                   ('y uno punto setenta y cinco por ciento', '1.75%')]
        for text, figure in samples:
            with self.subTest(text=text):
                self.assertEqual(rs.check_text(row(figure), lambda _: text), (1, [], []))
                value = rs._value(figure)
                self.assertEqual(rs.word_percent_values(text), {value})
                self.assertFalse(rs.found(f'{value + 0.001}%', rs.page_values(text)))
        self.assertEqual(rs.word_percent_values('veinticinco por ciento'), {25})
        self.assertEqual(rs.word_percent_values('uno punto cinco por ciento; veinte por ciento'), {1.5, 20})

    def test_spanish_decimal_word_percentages_do_not_match_suffixes(self):
        for text, suffixes in [
                ('uno punto setenta y cinco por ciento', ['75%', '5%']),
                ('cero punto seiscientos veinticinco por ciento', ['625%', '25%']),
                ('uno punto ciento veinticinco por ciento', ['125%', '25%']),
                ('cero punto trescientos setenta y cinco por ciento', ['375%', '75%'])]:
            for figure in suffixes:
                with self.subTest(text=text, figure=figure):
                    self.assertFalse(rs.found(figure, rs.page_values(text)))

    def test_mixed_spanish_decimal_runs_cannot_prove_suffix_rates(self):
        for text in ['uno punto 2 cinco por ciento',
                     'uno punto 25 cinco por ciento',
                     'uno punto 2.5 cinco por ciento',
                     'uno punto 2,500 cinco por ciento',
                     '1 punto cinco por ciento',
                     'uno punto cinco 25 por ciento',
                     'uno punto2 cinco por ciento',
                     'uno punto 2cinco cinco por ciento']:
            with self.subTest(text=text):
                self.assertEqual(rs.word_percent_values(text), set())
                self.assertFalse(rs.found('5%', rs.page_values(text)))
                self.assertEqual(rs.word_percent_values(text + '; veinte por ciento'), {20})
        self.assertEqual(rs.word_percent_values('cinco por ciento'), {5})
        self.assertEqual(rs.word_percent_values('uno punto cinco por ciento; veinte por ciento'), {1.5, 20})

    def test_spanish_malformed_decimal_runs_do_not_match_smaller_suffix(self):
        for text in ['menos uno punto setenta y cinco por ciento',
                     '- uno punto setenta y cinco por ciento',
                     '−uno punto setenta y cinco por ciento',
                     '+ uno punto setenta y cinco por ciento',
                     'uno punto cero cero cero cero cero cero uno por ciento',
                     'mil uno punto setenta y cinco por ciento',
                     'cero uno punto setenta y cinco por ciento',
                     'uno punto punto setenta y cinco por ciento',
                     'uno punto cinco cinco por ciento',
                     'uno punto veinticinco mil por ciento',
                     'uno punto veinticinco millones por ciento',
                     'uno punto setenta y por ciento',
                     'uno-punto-setenta y cinco por ciento',
                     'artículo uno punto setenta y cinco por ciento',
                     '1 uno punto setenta y cinco por ciento',
                     'uno punto cinco por cientos', 'uno punto cinco por cientox']:
            with self.subTest(text=text):
                self.assertEqual(rs.word_percent_values(text), set())

    def test_statutory_half_fraction_matches_only_percentage_tokens(self):
        source = ('The sum of the modified adjusted gross income of the taxpayer, '
                  'plus one-half of the social security benefits received during the taxable year, '
                  'exceeds the base amount.')
        for label in ['Benefits included in provisional income', 'First-tier inclusion']:
            guide_row = f'| {label} | one-half (50%), subject to the formula | [law]({URL}) |'
            self.assertEqual(rs.figures(guide_row), ['50%'])
            self.assertEqual(rs.check_text(guide_row, lambda _: source), (1, [], []))
        for text in ['one-half of the benefits', 'one half of the excess',
                     'The allowance is one\u00a0half of such income.',
                     'one-half of a benefit', 'one-half of the income',
                     'one-half of AGI', 'one-half of tax',
                     'For the 2026 period the allowance is one-half of the benefits.',
                     'Section 86 provides one-half of the benefits.',
                     'The amount is, plus one-half of the benefits; 24% applies separately.']:
            with self.subTest(source=text):
                values = rs.page_values(text)
                self.assertTrue(rs.found('50%', values))
                for wrong in ['$50', '$0.5', '50,000', '49%', '51%', '0.5%', '5000%']:
                    self.assertFalse(rs.found(wrong, values), (text, wrong))

    def test_half_fraction_rejects_complete_malformed_or_composed_runs(self):
        for text in ['one-third of the benefits', 'two halves of the benefits',
                     'two and one-half of the benefits', 'twenty-one-half of the benefits',
                     'one--half of the benefits', 'one, half of the benefits',
                     'one-half-half of the benefits', '-one-half of the benefits',
                     '\u2212one-half of the benefits', '- one-half of the benefits',
                     'negative one-half of the benefits', '2 one-half of the benefits',
                     '1 , one-half of the benefits', '1 . one-half of the benefits',
                     '1- one-half of the benefits', 'one 2 half of the benefits',
                     'one / one-half of the benefits', '1e one-half of the benefits',
                     '\u00a3one-half of the benefits', '$ one-half of the benefits',
                     'one-half dollar', 'one-half of a dollar',
                     'one-half of 1%', 'one-half of one percent',
                     'one-half of a percent', 'one-half of one-half of the benefits',
                     'someone-half of the benefits', 'one-halfway of the benefits']:
            with self.subTest(source=text):
                self.assertFalse(rs.found('50%', rs.page_values(text)))
        self.assertEqual(rs.check_text(row('25%'), lambda _: 'one-half of the benefits; 25% separately'),
                         (1, [], []))

    def test_half_fraction_unit_quantities_are_not_percentage_evidence(self):
        for text in ['one-half of a basis point', 'one-half of basis points',
                     'one-half of a BASIS POINT', 'one-half of the basis-points',
                     'one-half of a USD', 'one-half of an EUR',
                     'one-half of USDs', 'one-half of eur',
                     'one-half of a CHF', 'one-half of rupees',
                     'one-half of cents', 'one-half of percentages',
                     'one-half of a peso', 'one-half of a litre', 'one-half of a bp',
                     'one-half of a benefit unit', 'one-half of income litres']:
            with self.subTest(source=text):
                self.assertFalse(rs.found('50%', rs.page_values(text)))
                self.assertEqual(len(rs.check_text(row('50%'), lambda _: text)[1]), 1)

    def test_half_fraction_financial_base_requires_a_complete_token(self):
        for text in ['one-half of a taxon', 'one-half of benefitsreceived',
                     'one-half of incomein litres']:
            with self.subTest(source=text):
                self.assertFalse(rs.found('50%', rs.page_values(text)))

    def test_explicit_half_percent_cannot_be_rescaled_as_bare_ratio(self):
        for text in ['one-half per cent of the benefits', 'one half percent of the benefits',
                     '0.5%', '0.5 %', '0.5 percent', '0.5 per cent', '0,5 %']:
            with self.subTest(source=text):
                values = rs.page_values(text)
                self.assertTrue(rs.found('0.5%', values))
                self.assertFalse(rs.found('50%', values))
                self.assertEqual(len(rs.check_text(row('50%'), lambda _: text)[1]), 1)
        for text in ['5%', '5 percent', 'fifty per cent']:
            with self.subTest(source=text):
                self.assertFalse(rs.found('500%' if text.startswith('5') else '5000%', rs.page_values(text)))
        self.assertFalse(rs.found('5.2%', rs.page_values('0.052%')))
        self.assertTrue(rs.found('5.2%', rs.page_values('0.052')))

    def test_real_spanish_decimal_percent_keeps_explicit_rate_provenance(self):
        for text, value, correct, wrong in [
                ('cero coma cinco por ciento', 0.5, '0.5%', '50%'),
                ('catorce coma trescientos quince por ciento', 14.315, '14.315%', '1431.5%')]:
            with self.subTest(source=text):
                self.assertEqual(rs.word_percent_values(text), {value})
                values = rs.page_values(text)
                self.assertIn(value, values)
                self.assertNotIn(value, values.ratio_values)
                self.assertTrue(rs.found(correct, values))
                self.assertFalse(rs.found(wrong, values))
                self.assertEqual(rs.check_text(row(correct), lambda _: text), (1, [], []))
                self.assertEqual(len(rs.check_text(row(wrong), lambda _: text)[1]), 1)

    def test_explicit_spanish_hook_rate_provenance_contract(self):
        # Hook-contract coverage isolates explicit normalized rate values.
        # The real Spanish parser is tested separately above.
        for text, value, correct, wrong in [
                ('cero coma cinco por ciento', 0.5, '0.5%', '50%'),
                ('catorce coma trescientos quince por ciento', 14.315, '14.315%', '1431.5%')]:
            with self.subTest(source=text), mock.patch.object(rs, 'word_percent_values', return_value={value}):
                self.assertEqual(rs.check_text(row(correct), lambda _: text), (1, [], []))
                self.assertEqual(len(rs.check_text(row(wrong), lambda _: text)[1]), 1)

    def test_half_percent_provenance_preserves_bare_ratios_and_independent_occurrences(self):
        for source, figure in [('Rate sheet ratio: 0.5', '50%'), ('Rate sheet ratio: 0.052', '5.2%'),
                               ('0.5% applies here; the separate ratio is 0.5.', '50%'),
                               ('one-half of the benefits; an independent rate is 24%', '24%')]:
            with self.subTest(source=source):
                self.assertEqual(rs.check_text(row(figure), lambda _: source), (1, [], []))
        combined = f'| Rate | 50% | [first]({URL}) [second]({URL}/second) |'
        self.assertEqual(rs.check_text(combined, lambda u: '0.5%' if u == URL else '0.5'), (1, [], []))
        self.assertEqual(len(rs.check_text(combined, lambda _: '0.5 percent')[1]), 1)

    def test_fraction_evidence_does_not_replace_unreadable_or_unlinked_evidence(self):
        self.assertEqual(rs.check_text(row('50%'), lambda _: None), (1, [], [([URL], row('50%'))]))
        self.assertEqual(len(rs.check_text(row('50%'), lambda _: 'The unrelated rate is 24%.')[1]), 1)

    def test_german_million_amounts_match_the_complete_amount(self):
        for text, amount in [('50 Millionen Euro', 50_000_000),
                             ('750 Millionen Euro', 750_000_000),
                             ('12,5 Millionen', 12_500_000),
                             ('1 Million Euro', 1_000_000)]:
            with self.subTest(source=text):
                self.assertEqual(rs.check_text(row(f'{amount:,}'), lambda _: text), (1, [], []))
                self.assertEqual(len(rs.check_text(row(f'{amount + 1:,}'), lambda _: text)[1]), 1)

    def test_german_decimal_millions_do_not_match_a_suffix_or_wrong_scale(self):
        values = rs.page_values('12,5 Millionen Euro')
        for wrong in ['5,000,000', '125,000,000', '1,250,000', '12,500,001']:
            with self.subTest(wrong=wrong):
                self.assertFalse(rs.found(wrong, values))

    def test_german_grouped_coefficients_do_not_match_the_last_group(self):
        for separator in [' ', '\u00a0', '\u202f', '\u2009', '.', "'", '\u2019']:
            for coefficient, whole, suffix in [('1' + separator + '234,5', 1_234_500_000, 234_500_000),
                                                ('1' + separator + '750', 1_750_000_000, 750_000_000)]:
                with self.subTest(coefficient=coefficient):
                    text = coefficient + ' Millionen Euro'
                    self.assertEqual(rs.check_text(row(f'{whole:,}'), lambda _: text), (1, [], []))
                    self.assertFalse(rs.found(f'{suffix:,}', rs.page_values(text)))

    def test_german_millions_do_not_recover_malformed_or_signed_coefficients(self):
        for text in ['12,5,0 Millionen', '12.5 Millionen', '1 23,5 Millionen',
                     '1.234 567,5 Millionen', '-12,5 Millionen', '−12,5 Millionen',
                     '- 12,5 Millionen', '−\u00a012,5 Millionen', '12,5 Millionenzahl']:
            with self.subTest(source=text):
                for wrong in ['5,000,000', '12,500,000', '23,500,000', '234,500,000', '567,500,000']:
                    self.assertFalse(rs.found(wrong, rs.page_values(text)))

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
                    mock.patch.object(rs.subprocess, 'run', return_value=mock.Mock(stdout=raw, returncode=0)) as fetch:
                n, misses, unavailable = rs.check_text(row(figure))
                self.assertEqual((n, misses, len(unavailable)), (1, [], 1))
                rs.fetch(URL)
                self.assertEqual(fetch.call_count, 1)  # unavailable response stays cached

    def test_radware_words_in_ordinary_page_do_not_hide_wrong_figures(self):
        for raw in [b'<title>Tax guidance</title>Verifying your browser before proceeding. Radware Page.',
                    b'<title>Radware Page</title>Ordinary legal provision.']:
            raw += b'The rate is 24%. ' * 40 + b'\n200'
            with mock.patch.dict(rs._cache, {}, clear=True), \
                    mock.patch.object(rs.subprocess, 'run', return_value=mock.Mock(stdout=raw, returncode=0)):
                n, misses, unavailable = rs.check_text(row('25%'))
                self.assertEqual((n, len(misses), unavailable), (1, 1, []))

    def test_quoted_german_numeric_percent_already_matches(self):
        self.assertEqual(rs.check_text(row('5%'), lambda _: '5 vom Hundert des Bruttobetrags'), (1, [], []))
        self.assertEqual(len(rs.check_text(row('15%'), lambda _: '5 vom Hundert des Bruttobetrags')[1]), 1)

    def test_derived_boundary_is_not_invented_from_a_base(self):
        self.assertEqual(len(rs.check_text(row('52,886.01'), lambda _: '52,886')[1]), 1)
        self.assertEqual(rs.check_text(row('52,886.01 (derived: add one cent to 52,886)'), lambda _: '52,886'), (1, [], []))
