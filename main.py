#!/usr/bin/env python3
"""AI Agents or Humans: One Line - Who Earns More by 2027? - entry program.

The line picks a side outright - AI agents - and gives one concrete
mechanism for why: scale. An agent books a thousand meetings a day;
the human attends one. The joke lands on the very last word, when
the human's single attended meeting is measured against the agent's
thousand booked ones - and the side is taken without hedging.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 280 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# One scene, one punch: the agent books meetings at machine scale
# while the human attends a single one. Side taken (agents), reason
# given (a thousand meetings a day), twist on the final word.
ENTRY_LINE = (
    "By 2027, the agent that books a thousand meetings a day earns "
    "more than the human who attends one."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line only: single sentence, 1-280 characters, no whitespace."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not start or end with space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    # It must answer the question outright: agents earn more, by 2027,
    # because of the scale of what they book versus what a human attends.
    lowered = line.lower()
    assert "2027" in lowered, "entry must name the year 2027"
    assert "agent" in lowered, "entry must name the agent"
    assert "human" in lowered, "entry must name the human"
    assert "thousand" in lowered, "entry must quote the scale"
    assert line.endswith("one."), "entry must end on the twist word"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line.
    # Checked twice over: as text (must equal the line) and as raw bytes
    # (must be the line's UTF-8 bytes and nothing else - no trailing
    # newline, no BOM, no padding).
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_LINE
    assert 1 <= len(written) <= 280
    raw = target.read_bytes()
    assert raw == ENTRY_LINE.encode("utf-8"), "entry.txt must hold the line and nothing else"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
