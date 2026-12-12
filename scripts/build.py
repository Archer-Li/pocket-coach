"""Build the single-paste prompt using only the Python standard library."""
import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULES = (
    "00-core.md",
    "10-setup.md",
    "20-food.md",
    "30-body-activity.md",
    "40-coach.md",
    "50-review.md",
    "60-safety.md",
    "70-storage.md",
)
OUTPUT = ROOT / "dist" / "coach.zh-CN.txt"


def read(path):
    return path.read_text(encoding="utf-8-sig")


def render(language="zh-CN"):
    base = ROOT / "prompts"
    folder = {"zh-CN": base, "en": base / "en"}[language]
    sections = []
    for name in MODULES:
        contents = read(folder / name).strip()
        if not contents:
            raise ValueError("Empty prompt module: " + name)
        sections.append(contents)
    if language == "en":
        schema, formulas = re.findall(r"```text\n.*?\n```", read(base / "70-storage.md"), re.S)
        for token, block in (("{{SCHEMA}}", schema), ("{{FORMULAS}}", formulas)):
            if sections[-1].count(token) != 1:
                raise ValueError("Expected one " + token)
            sections[-1] = sections[-1].replace(token, block)
    return ("# Pocket Coach v0.1\n\n" + "\n\n".join(sections) + "\n").encode("utf-8")


def artifacts():
    docs = ROOT / "docs"
    dist = OUTPUT.parent
    for language, suffix, site, other in (
        ("zh-CN", "", "index.html", "en.html"),
        ("en", ".en", "en.html", "index.html"),
    ):
        prompt = render(language)
        yield dist / f"coach.{language}.txt", prompt
        template = read(docs / f"landing{suffix}.template.html")
        for key, value in {
            "STYLE": read(docs / "landing.css"),
            "SCRIPT": read(docs / "landing.js"),
            "PROMPT": html.escape(prompt.decode("utf-8")),
        }.items():
            token = "{{" + key + "}}"
            if template.count(token) != 1:
                raise ValueError("Expected one " + token)
            template = template.replace(token, value)
        template += "\n<!--\n" + read(ROOT / "LICENSE") + "-->\n"
        yield docs / site, template.replace("{{OTHER}}", other).encode("utf-8")
        url = "https://archer-li.github.io/pocket-coach/" + other
        offline = template.replace("{{OTHER}}", url).replace(',url("ridge.png")', '')
        offline = offline.replace('url("moments.png")', 'none').replace('</style>', '.photo{display:none}</style>')
        yield dist / f"SheetCoach{suffix}.html", offline.encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify both languages.")
    args = parser.parse_args()
    for path, expected in artifacts():
        if args.check:
            if not path.is_file() or path.read_bytes() != expected:
                parser.exit(1, f"{path.name} missing or stale. Run python scripts/build.py.\n")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(expected)
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
