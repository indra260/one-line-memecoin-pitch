"""One-Line Memecoin Pitch entry.

Writes the single pitch line to /output/entry.txt when that directory
exists (the grader mount), otherwise to output/entry.txt next to this
file. Deterministic: same bytes on every run, no trailing newline.
"""

import os
import sys

ENTRY = (
    "MuteCoin ($MUTE): hold 100 to silence the group chat; "
    "hold 1,000 to find out what they said about you."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main():
    # Self-check against the sealed gate: UTF-8 text, 1-160 characters,
    # not only white space, exactly one sentence.
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence only"
    assert "\n" not in ENTRY, "entry must be a single line"
    ENTRY.encode("utf-8")

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)

    # Read back and verify byte-for-byte: no trailing newline sneaks in,
    # and what the judge reads is exactly the line checked above.
    with open(path, "rb") as fh:
        written = fh.read()
    assert written == payload, "written bytes differ from checked entry"
    assert not written.endswith(b"\n"), "no trailing newline allowed"
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
