"""Synthetic printed-prose regressions; no source access or tax-rule tests."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location(
    'wrapped_lek_reader', Path(__file__).parents[1] / 'scripts/check-row-sources.py')
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)


def prose(amount='5 000\n000'):
    # Admitted wrap shape; ellipses deliberately avoid pretending to quote a whole law.
    return f'b) dhurimet ... shkronjën “a” deri në {amount} lekë për tatimpagues ...'


class WrappedLekMoney(unittest.TestCase):
    def test_admitted_continuous_prose_wrap(self):
        self.assertTrue(rs.found('5,000,000', rs.page_values(prose())))

    def test_literal_amounts_and_exact_wrong_values(self):
        for amount, value in [('1 000\n000', 1_000_000),
                              ('12 345\n678', 12_345_678),
                              ('1 234\n567 890', 1_234_567_890)]:
            with self.subTest(amount=amount):
                self.assertEqual(rs.wrapped_lek_money_values(prose(amount)), {value})
                self.assertTrue(rs.found(f'{value:,}', rs.page_values(prose(amount))))
                for wrong in [f'{value + 1:,}', f'{value - 1:,}', f'{value:,}.01',
                              f'{value * 10:,}', f'{value // 10:,}']:
                    self.assertFalse(rs.found(wrong, rs.page_values(prose(amount))), wrong)

    def test_supported_group_spaces_and_crlf(self):
        for space in [' ', '\u00a0', '\u202f', '\u2009']:
            for newline in ['\n', '\r\n']:
                with self.subTest(space=repr(space), newline=repr(newline)):
                    source = prose('5' + space + '000' + newline + '000')
                    self.assertEqual(rs.wrapped_lek_money_values(source), {5_000_000})
        self.assertEqual(rs.wrapped_lek_money_values(prose().replace('deri në', 'DERI NË')
                                                     .replace('lekë', 'LEK')), {5_000_000})

    def test_requires_continuous_prose_not_bare_fragment(self):
        for source in ['deri në 5 000\n000 lekë', '5 000\n000 lekë',
                       'Pragu deri në 5 000\n000 lekë për tatimpagues ...',
                       'b) dhurimet sipas ligjit deri në 5 000\n000 lekë',
                       'b) dhurimet sipas ligjit deri në 5 000\n000 lekë paguhet',
                       'b) dhurimet sipas ligjit 5 000\n000 lekë për tatimpagues ...']:
            with self.subTest(source=source):
                self.assertEqual(rs.wrapped_lek_money_values(source), set())
                self.assertFalse(rs.found('5,000,000', rs.page_values(source)))

    def test_no_columns_lists_or_page_break_join(self):
        for amount in ['5 000\n 000', '5 000\n\t000', '5 000\t000',
                       '5 000  000', '5 000\n\n000', '5 000\f000',
                       '5 000\r000', '5 000\n000. 000', '5 000\n(000)',
                       '5 000\n000\n000', '5 000\n000|000']:
            with self.subTest(amount=repr(amount)):
                self.assertEqual(rs.wrapped_lek_money_values(prose(amount)), set())
                self.assertFalse(rs.found('5,000,000', rs.page_values(prose(amount))))
        for prefix in ['1. ', '5) ', '- ', '+ ', '− ', '• ', 'Tax: ', 'Tax\t', 'Tax  ']:
            with self.subTest(prefix=prefix):
                self.assertEqual(rs.wrapped_lek_money_values(prefix + prose()), set())

    def test_rejects_complete_malformed_run_without_suffix_recovery(self):
        for amount in ['1 5 000\n000', '1,5 000\n000', '1 ,5 000\n000',
                       '1.5 000\n000', '1 .5 000\n000', '1-5 000\n000',
                       '05 000\n000', '5 00\n000', '5000\n000',
                       '5 000\n00', '5 000\n0000', '5 000\n000 12',
                       '5 000\n000,50', '5 000\n000.50', '5 000,\n000',
                       '5 000-\n000', '-5 000\n000', '- 5 000\n000',
                       '+5 000\n000', '−5 000\n000', '− 5 000\n000',
                       '5 000\n+000', '5 000\n1 000 000']:
            with self.subTest(amount=amount):
                self.assertEqual(rs.wrapped_lek_money_values(prose(amount)), set())
                self.assertFalse(rs.found('5,000,000', rs.page_values(prose(amount))))

    def test_explicit_money_unit_boundary(self):
        for unit in ['euros', '%', 'lekëx', 'lekë1', 'lekësh', 'lek/lekë']:
            source = prose().replace('lekë', unit)
            with self.subTest(unit=unit):
                self.assertEqual(rs.wrapped_lek_money_values(source), set())
                self.assertFalse(rs.found('5,000,000', rs.page_values(source)))

    def test_rejects_huge_or_precision_colliding_integers(self):
        for amount in ['9 007 199\n254 740 993', '9 007 199\n254 740 992',
                       '8 589\n934 592', '1 000\n' + '000 ' * 120 + '000']:
            with self.subTest(amount=amount[:60]):
                self.assertEqual(rs.wrapped_lek_money_values(prose(amount)), set())
        source = prose('1 234\n567 890')
        self.assertFalse(rs.found('1,234,567,890.000001', rs.page_values(source)))
        self.assertFalse(rs.found('1,234,567,890.01', rs.page_values(source)))

    def test_independent_following_literals_and_rates_still_work(self):
        for bad in ['1 5 000\n000', '5 000\n1 000 000']:
            source = prose(bad) + ' Tjetra 1 000 000 lekë dhe 3.4%.'
            self.assertEqual(rs.wrapped_lek_money_values(source), set())
            self.assertFalse(rs.found('5,000,000', rs.page_values(source)))
            self.assertTrue(rs.found('1,000,000', rs.page_values(source)))
            self.assertTrue(rs.found('3.4%', rs.page_values(source)))
        source = prose() + ' Tjetra 1 000 000 lekë dhe 3.4%.'
        self.assertEqual(rs.wrapped_lek_money_values(source), {5_000_000})
        self.assertTrue(rs.found('1,000,000', rs.page_values(source)))
        self.assertTrue(rs.found('3.4%', rs.page_values(source)))

    def test_unwrapped_and_spaced_cents_contract_unchanged(self):
        self.assertTrue(rs.found('5,000,000', rs.page_values('5 000 000 lekë')))
        self.assertEqual(rs.wrapped_lek_money_values('5 000 000 lekë'), set())
        self.assertEqual(rs.spaced_cent_values('7 455\n70'), set())
        self.assertFalse(rs.found('5,000,000.01', rs.page_values(prose())))

    def test_layout_guard_sees_raw_text_before_other_normalizers(self):
        source = prose().replace('dhurimet ... shkronjën', 'dhurimet(5억원),shkronjën')
        self.assertEqual(rs.wrapped_lek_money_values(source), set())
        self.assertFalse(rs.found('5,000,000', rs.page_values(source)))
        self.assertTrue(rs.found('500,000,000', rs.page_values(source)))
        self.assertEqual(rs.wrapped_lek_money_values(
            prose().replace('dhurimet', 'dhurimet ١')), set())


if __name__ == '__main__':
    unittest.main()
