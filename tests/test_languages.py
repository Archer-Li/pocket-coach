import html
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class LanguageTests(unittest.TestCase):
    def test_same_storage_contract(self):
        def blocks(language):
            text = (ROOT / "dist" / f"coach.{language}.txt").read_text(encoding="utf-8")
            return re.findall(r"```text\n.*?\n```", text, re.S)

        self.assertEqual(len(blocks("en")), 2)
        self.assertEqual(blocks("en"), blocks("zh-CN"))

    def test_language_pages(self):
        for language, page, offline, other in (
            ("en", "en.html", "SheetCoach.en.html", "index.html"),
            ("zh-CN", "index.html", "SheetCoach.html", "en.html"),
        ):
            prompt = (ROOT / "dist" / f"coach.{language}.txt").read_text(encoding="utf-8")
            self.assertEqual(len(re.findall("^## ", prompt, re.M)), 8)
            self.assertIn("@Archer-Li", prompt)
            if language == "en":
                self.assertNotRegex(prompt, r"[\u4e00-\u9fff]")
            for path in (ROOT / "docs" / page, ROOT / "dist" / offline):
                content = path.read_text(encoding="utf-8")
                self.assertIn(f'<html lang="{language}">', content)
                self.assertNotIn("{{", content)
                field = re.search(r"<textarea[^>]*>(.*?)</textarea>", content, re.S)
                self.assertEqual(html.unescape(field[1]), prompt)
                target = other if path.parent.name == "docs" else "https://archer-li.github.io/pocket-coach/" + other
                self.assertIn(f'href="{target}"', content)
