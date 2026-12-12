"""Check the schema and formula references distributed in the prompt."""
import re
import unittest
from pathlib import Path


PROMPT_PATH = Path(__file__).resolve().parents[1] / "prompts" / "70-storage.md"


class StorageContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        prompt = PROMPT_PATH.read_text(encoding="utf-8-sig")
        schema, formula_block = re.findall(r"```text\n(.*?)\n```", prompt, re.S)
        cls.columns = {
            name: fields.split(",")
            for name, fields in (line.split(": ", 1) for line in schema.splitlines())
        }
        cls.formulas = dict(
            zip(cls.columns["Daily Summary"][1:-1], formula_block.splitlines())
        )
        cls.formula_count = len(formula_block.splitlines())

    def column_letter(self, sheet, field):
        return chr(ord("A") + self.columns[sheet].index(field))

    def test_schema_has_five_unique_tab_definitions(self):
        self.assertEqual(
            tuple(self.columns),
            ("Settings", "Food Log", "Body Metrics", "Activity Log", "Daily Summary"),
        )
        for sheet, fields in self.columns.items():
            with self.subTest(sheet=sheet):
                self.assertEqual(len(fields), len(set(fields)))
                self.assertTrue(all(re.fullmatch(r"[a-z][a-z0-9_]*", field) for field in fields))
        for sheet in ("Food Log", "Body Metrics", "Activity Log"):
            self.assertEqual(self.columns[sheet][:2], ["record_id", "local_date"])

    def test_summary_formula_order_excludes_date_and_coverage_mark(self):
        self.assertEqual(self.formula_count, 10)
        self.assertEqual(
            tuple(self.formulas),
            (
                "food_count", "kcal", "protein_g", "carbs_g", "fat_g", "fiber_g",
                "kcal_remaining", "active_kcal", "activity_basis", "morning_weight_kg",
            ),
        )
        for field, formula in self.formulas.items():
            with self.subTest(field=field):
                self.assertTrue(formula.startswith("="))
                self.assertEqual(formula.count("("), formula.count(")"))

    def test_nutrients_use_the_same_columns_for_completeness_and_sum(self):
        date_column = self.column_letter("Food Log", "local_date")
        for field in ("kcal", "protein_g", "carbs_g", "fat_g", "fiber_g"):
            with self.subTest(field=field):
                column = self.column_letter("Food Log", field)
                formula = self.formulas[field]
                date_range = f"'Food Log'!${date_column}$2:${date_column}"
                nutrient_range = f"'Food Log'!${column}$2:${column}"
                self.assertIn(f'COUNTIFS({date_range},$A2,{nutrient_range},"<>")<>$B2', formula)
                self.assertIn(f"SUMIF({date_range},$A2,{nutrient_range})", formula)

    def test_activity_picks_one_source_and_does_not_change_budget(self):
        activity = self.formulas["active_kcal"]
        basis = self.formulas["activity_basis"]
        budget = self.formulas["kcal_remaining"]
        self.assertIn('IF($J2="daily_total","daily_total","session")', activity)
        self.assertLess(basis.index('"daily_total"'), basis.index('"logged_sessions"'))
        self.assertIn('VLOOKUP("energy_kcal"', budget)
        self.assertNotIn("Activity Log", budget)
        self.assertNotIn("$I2", budget)


if __name__ == "__main__":
    unittest.main()
