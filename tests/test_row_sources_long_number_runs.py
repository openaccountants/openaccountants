"""A long run of numbers (a tax table) must not stall the Spanish percentage reader."""
import importlib.util
from pathlib import Path
import time
import unittest

spec = importlib.util.spec_from_file_location('row_sources_long_runs', Path(__file__).parents[1] / 'scripts/check-row-sources.py')
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)

TABLE = ', '.join(f'{n},{n % 100:02d}' for n in range(11_265, 11_265 + 400))


class LongNumberRuns(unittest.TestCase):
    def test_table_without_spanish_percentage_returns_at_once(self):
        start = time.monotonic()
        values, text = rs.spanish_decimal_percent_values_and_text(TABLE)
        self.assertLess(time.monotonic() - start, 2)
        self.assertEqual(values, set())
        self.assertEqual(text, TABLE)

    def test_table_on_a_spanish_page_still_finishes_and_reads_the_rate(self):
        page = TABLE + ' . El tipo es uno coma cinco por ciento.'
        start = time.monotonic()
        values, _ = rs.spanish_decimal_percent_values_and_text(page)
        self.assertLess(time.monotonic() - start, 5)
        self.assertEqual(values, {1.5})


if __name__ == '__main__':
    unittest.main()
