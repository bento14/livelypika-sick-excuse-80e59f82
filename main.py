"""One Line: The Funniest Excuse for Calling in Sick — entry.

Built from 25 candidates (CANDIDATES.md): sliced rubric per judge
criterion plus a head-to-head gate. The winner addresses the boss
first (so it is unmistakably a call-in excuse), then lets last
night's leftovers unionize and stage a walkout through the speaker,
so the punchline lands on the final two words.
"""

import os
from pathlib import Path

# Second editing pass: the line is assembled from its three beats so
# each can be checked against the criterion it carries — address
# (C1, a real call-in excuse), cause (the specific premise), and
# punchline (C3, the walkout landing last).
ADDRESS = "Sorry, boss, I can't come in"
CAUSE = "last night's leftovers have unionized"
PUNCHLINE = "are staging a walkout through me"
CHAR_CAP = 160


def validate_entry(entry: str) -> str:
    """Gate-check the assembled line; raise (not assert, so the
    checks survive `python -O`) on any rule the bounty states."""
    if not 1 <= len(entry) <= CHAR_CAP:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-{CHAR_CAP}")
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not have surrounding white space")
    if any(ch in entry for ch in "\n\r\t"):
        raise ValueError("must stay one line")
    if "  " in entry:
        raise ValueError("no double spaces")
    if "boss" not in entry:
        raise ValueError("excuse is addressed to the boss")
    if not entry.endswith("through me."):
        raise ValueError("punchline lands last")
    return entry


def build_entry() -> str:
    for beat in (ADDRESS, CAUSE, PUNCHLINE):
        if not beat or beat != beat.strip():
            raise ValueError(f"malformed beat: {beat!r}")
    return validate_entry(f"{ADDRESS}: {CAUSE} and {PUNCHLINE}.")


def write_entry(entry: str, out_dir: Path) -> Path:
    """Write entry.txt atomically (temp file + rename in the same
    directory) so a grader never reads a half-written entry, with
    no trailing newline added."""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_bytes(entry.encode("utf-8"))
    os.replace(tmp, target)
    return target


def main() -> None:
    entry = build_entry()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(entry, out_dir)
    print(len(entry), entry)


if __name__ == "__main__":
    main()
