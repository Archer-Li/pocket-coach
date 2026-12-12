"""Build the single-paste prompt using only the Python standard library."""
import argparse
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
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_bytes() != expected:
            parser.exit(1, "Prompt is missing or stale. Run python scripts/build.py.\n")
    else:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_bytes(expected)
    print(f"{OUTPUT.relative_to(ROOT)} ({len(expected.decode('utf-8'))} characters)")


if __name__ == "__main__":
    main()
