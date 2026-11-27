"""Entry for make.fun's Funniest Autocorrect Fail bounty.

The program writes one line, under 200 characters, that reads as a funny
autocorrect fail, to entry.txt in the output directory. It uses nothing
outside this repository: no network, no clock, no environment secrets.
Running it twice writes the same bytes.
"""

import os
from pathlib import Path

# One line, 34 characters. The intended word is "sermon": a text to the
# pastor saying his sermon "moved me" leaves no other fit, and "semen"
# turns the compliment into an embarrassing slip.
ENTRY = "Pastor, your semen moved me today!"


def output_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    text = ENTRY
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 199, "entry must be 1 to 199 characters"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
