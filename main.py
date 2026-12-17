"""Write the one-line job explanation for grandma to the grader's file."""

import os
from pathlib import Path

ENTRY = (
    "Grandma, I'm a cloud engineer: I keep companies' filing cabinets "
    "in the sky, hand out the keys, and fix leaks when the sky rains."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one sentence, <= 25 words.
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
