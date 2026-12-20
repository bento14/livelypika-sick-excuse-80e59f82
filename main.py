"""One Line: The Funniest Excuse for Calling in Sick — entry.

Built from 25 candidates (CANDIDATES.md): sliced rubric per judge
criterion plus a head-to-head gate. The winner addresses the boss
first (so it is unmistakably a call-in excuse), then lets last
night's leftovers unionize and stage a walkout through the speaker,
so the punchline lands on the final two words.
"""

import os

# Second editing pass: the line is assembled from its three beats so
# each can be checked against the criterion it carries — address
# (C1, a real call-in excuse), cause (the specific premise), and
# punchline (C3, the walkout landing last).
ADDRESS = "Sorry, boss, I can't come in"
CAUSE = "last night's leftovers have unionized"
PUNCHLINE = "are staging a walkout through me"
CHAR_CAP = 160


def build_entry() -> str:
    entry = f"{ADDRESS}: {CAUSE} and {PUNCHLINE}."
    assert 1 <= len(entry) <= CHAR_CAP, len(entry)
    assert "\n" not in entry, "must stay one line"
    assert "boss" in entry, "excuse is addressed to the boss"
    assert entry.endswith("through me."), "punchline lands last"
    assert entry.strip(), "not only white space"
    return entry


def main() -> None:
    entry = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(len(entry), entry)


if __name__ == "__main__":
    main()
