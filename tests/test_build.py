import importlib.util
import unittest
from pathlib import Path

BUILD_PATH = Path(__file__).resolve().parents[1] / "scripts" / "build.py"
SPEC = importlib.util.spec_from_file_location("build_prompt", BUILD_PATH)
BUILD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILD)


class BuildTests(unittest.TestCase):
    def test_distribution_matches_sources(self):
        rendered = BUILD.render()
        self.assertEqual(BUILD.OUTPUT.read_bytes(), rendered)
        self.assertFalse(rendered.startswith(b"\xef\xbb\xbf"))
        self.assertNotIn(b"\r", rendered)

    def test_every_module_is_present_once(self):
        self.assertEqual(len(BUILD.MODULES), len(set(BUILD.MODULES)))
        self.assertEqual(
            set(BUILD.MODULES),
            {path.name for path in (BUILD.ROOT / "prompts").glob("*.md")},
        )
        prompt = BUILD.render().decode("utf-8")
        for name in BUILD.MODULES:
            first_line = (BUILD.ROOT / "prompts" / name).read_text(
                encoding="utf-8-sig"
            ).splitlines()[0]
            self.assertEqual(prompt.count(first_line), 1, first_line)

    def test_main_entry_is_self_contained(self):
        prompt = BUILD.render().decode("utf-8")
        for section in (
            "首次引导", "BMI", "Food Log", "Body Metrics",
            "Activity Log", "Daily Summary", "Settings",
        ):
            self.assertIn(section, prompt)
