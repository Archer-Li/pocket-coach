"""Build the single-paste prompt using only the Python standard library."""
import argparse
import html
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


def render():
    sections = []
    for name in MODULES:
        contents = (ROOT / "prompts" / name).read_text(encoding="utf-8-sig").strip()
        if not contents:
            raise ValueError("Empty prompt module: " + name)
        sections.append(contents)
    return ("# SheetCoach v0.1\n\n" + "\n\n".join(sections) + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the committed artifact.")
    args = parser.parse_args()
    expected = render()
    page = OUTPUT.with_name("SheetCoach.html")
    template = (ROOT / "docs" / "landing.template.html").read_text(encoding="utf-8")
    if template.count("{{PROMPT}}") != 1:
        raise ValueError("Expected one prompt placeholder")
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    template += "\n<!--\n" + license_text + "-->\n"
    rendered = template.replace("{{PROMPT}}", html.escape(expected.decode("utf-8"))).encode("utf-8")
    site = ROOT / "docs" / "index.html"
    if args.check:
        if not site.is_file() or site.read_bytes() != rendered:
            parser.exit(1, "Site is missing or stale. Run python scripts/build.py.\n")
        if not page.is_file() or page.read_bytes() != rendered:
            parser.exit(1, "Landing page is missing or stale. Run python scripts/build.py.\n")
        if not OUTPUT.is_file() or OUTPUT.read_bytes() != expected:
            parser.exit(1, "Prompt is missing or stale. Run python scripts/build.py.\n")
    else:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_bytes(expected)
        page.write_bytes(rendered)
        site.write_bytes(rendered)
    print(f"{OUTPUT.relative_to(ROOT)} ({len(expected.decode('utf-8'))} characters)")


if __name__ == "__main__":
    main()
