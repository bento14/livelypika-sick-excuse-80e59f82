"""One Line: The Funniest Excuse for Calling in Sick — v2 entry.

Second pass (thinking_revised): v1's unionized leftovers was
abstract corporate wordplay with no body and no symptom, and it
fell from 379th to 1369th. The v2 line is assembled from three
escalating beats so each can be checked against the criterion
it carries: the boss-addressed refusal first (C1, unmistakably
a call-in excuse), the physical cause, a cough violent enough
to summon ancestors (C2, a scene instead of a metaphor), and
the punchline action last, the ancestors checking the fever
and doing the calling-in themselves (C3, lands hardest).
One line, at most 160 characters, to /output/entry.txt.
"""

import os
from pathlib import Path

# Beat 1: addressee plus refusal, so the excuse is explicit
# before the joke starts and never depends on inference.
ADDRESS = "Sorry, boss, I can't come in"
# Beat 2: the symptom, escalated past plausibility on purpose;
# a cough you can picture beats a metaphor you decode.
CAUSE = "I coughed so hard my ancestors appeared"
# Beat 3: the fever check makes the sickness concrete, then
# the ancestors take over the phone call as the punchline.
PUNCHLINE = "checked my fever, and called in sick for me"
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
    if "fever" not in entry:
        raise ValueError("the sickness stays concrete")
    if "ancestors appeared" not in entry:
        raise ValueError("the cough must summon the ancestors")
    if not entry.endswith("for me."):
        raise ValueError("punchline lands last")
    return entry


def build_entry() -> str:
    for beat in (ADDRESS, CAUSE, PUNCHLINE):
        if not beat or beat != beat.strip():
            raise ValueError(f"malformed beat: {beat!r}")
    return validate_entry(f"{ADDRESS}: {CAUSE}, {PUNCHLINE}.")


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
