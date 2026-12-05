"""Offline regressions for literal Mexican statutory money expressions."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location(
    "mx_row_sources", Path(__file__).resolve().parents[1] / "scripts/check-row-sources.py")
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)


class MexicanMoney(unittest.TestCase):
    def test_complete_statutory_peso_and_udi_expressions(self):
        for text, amount in [
            ("tres millones quinientos mil pesos", 3_500_000),
            ("TRES MILLONES\nQUINIENTOS MIL PESOS", 3_500_000),
            ("setecientas cincuenta mil unidades de inversión", 750_000),
            ("setecientas\ncincuenta mil unidades de inversión", 750_000),
            ("doscientas unidades de inversión", 200),
            ("un peso", 1),
            (",tres mil pesos", 3000),
            (".tres mil pesos", 3000),
            ("un millón de pesos", 1_000_000),
            ("tres millones quinientos mil euros", 3_500_000),
        ]:
            with self.subTest(text=text):
                self.assertEqual(rs.spanish_money_values(text), {amount})
                self.assertTrue(rs.found(f"{amount:,}", rs.page_values(text)))

    def test_wrong_scales_and_partial_compounds_stay_missing(self):
        for text, wrong in [
            ("tres millones quinientos mil pesos", "500,000"),
            ("tres millones quinientos mil pesos", "35,000,000"),
            ("setecientas cincuenta mil unidades de inversión", "50,000"),
            ("setecientas cincuenta mil unidades de inversión", "7,500,000"),
        ]:
            with self.subTest(text=text, wrong=wrong):
                self.assertFalse(rs.found(wrong, rs.page_values(text)))

    def test_unsupported_units_and_malformed_whole_runs_stay_missing(self):
        for text in [
            "tres millones quinientos mil personas",
            "setecientas cincuenta mil unidades",
            "setecientas cincuenta mil unidades de inversiónextra",
            "tres millones quinientos mil pesoscopias",
            "menos tres millones quinientos mil pesos",
            "un billón tres millones quinientos mil pesos",
            "tres punto cinco millones de pesos",
            "tres millones millones quinientos mil pesos",
            "cero tres millones quinientos mil pesos",
            "tres millones quinientos mil mil pesos",
            "artículo tres millones quinientos mil pesos",
            "4 tres millones quinientos mil pesos",
            "treinta y una mil unidades de inversión",
            "veintiuna mil unidades de inversión",
            "quinientas una mil unidades de inversión",
            "veintiún mil pesos",
            "− tres mil pesos",
            "- tres mil pesos",
            "+ tres mil pesos",
            "-tres mil pesos",
            "-veinte mil pesos",
            "x-tres mil pesos",
            "5.tres mil pesos",
        ]:
            with self.subTest(text=text):
                self.assertEqual(rs.spanish_money_values(text), set())

    def test_linked_rows_use_literals_without_bypassing_missing_evidence(self):
        url = "https://tax.example.gov/statute"
        row = f"| Ceiling | MXN 3,500,000 | [law]({url}) |"
        self.assertEqual(rs.check_text(row, lambda _: "tres millones quinientos mil pesos"),
                         (1, [], []))
        _, misses, unreadable = rs.check_text(row, lambda _: "tres millones de pesos")
        self.assertEqual([m[0] for m in misses], ["3,500,000"])
        self.assertEqual(unreadable, [])
        _, misses, unreadable = rs.check_text(row, lambda _: None)
        self.assertEqual(misses, [])
        self.assertEqual(len(unreadable), 1)


if __name__ == "__main__":
    unittest.main()
