"""Entry program for 'The Self-Checkout Is Judging You'.

The whole entry is one line, under 200 characters: the judgmental
self-checkout speaks to a shopper buying twelve yoghurts and nothing
else, ending on the machine's deadpan verdict about the bagging area.
The program asserts the 200-character cap before writing, so the
gate can never fail on length.
"""

import sys
from pathlib import Path

LINE = "Twelve yoghurts and not one spoon. Unexpected item in the bagging area: your life choices."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.endswith("."), "checkout remark should land on a full stop"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
