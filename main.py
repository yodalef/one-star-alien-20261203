# Entry for "One-Star Earth: An Alien's Verdict" — a make.fun one-liner.
import os

TEXT = "★☆☆☆☆ — Gravity is mandatory, the weather is unskippable ads, and locals pay rent to live here. Would not invade again."
LIMIT = 160


def entry() -> str:
    text = TEXT.strip()
    assert text, "the review must not be empty"
    assert len(text) <= LIMIT, "the review is over the 160 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
