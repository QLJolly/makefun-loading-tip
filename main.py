"""Write one loading-screen tip for real life to entry.txt."""

import os

TIP = (
    "Tip: Take the trash out tonight; tomorrow's slipper sprint "
    "to the curb is an unskippable cutscene."
)


def validate(tip: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert tip.strip(), "tip must not be blank"
    assert 1 <= len(tip) <= 160, "tip must be 1-160 characters"
    assert len(tip.split()) <= 25, "tip must be at most 25 words"
    assert tip.endswith(".") and tip.count(".") == 1, "tip must be one sentence"


def main() -> None:
    validate(TIP)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(TIP)


if __name__ == "__main__":
    main()
