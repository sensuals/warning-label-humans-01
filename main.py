"""Write the warning label to entry.txt.

The label is one plain sentence in the voice of a box warning.
It opens with the warning itself, then names the one-second
failure almost everyone has lived: a name forgotten in the
middle of the handshake, and the years spent avoiding having
to say it out loud.
"""

import os

ENTRY = (
    "Warning: forgets your name mid-handshake, "
    "then avoids saying it for years."
)
OUTPUT_NAME = "entry.txt"
MAX_WORDS = 25
MAX_CHARS = 180


def check_gate(text):
    # The contest gate: UTF-8 text of 1 to 180 characters, not
    # only white space. The judge brief also caps the label at
    # 25 words in one plain line, so fail loudly here rather
    # than write an entry the judge would mark down.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-180 gate"
    assert text.strip(), "entry is only white space"
    assert len(text.split()) <= MAX_WORDS, "entry over 25 words"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    # The harness runs this program twice and compares the
    # bytes, so the label above is a fixed constant: no clock,
    # no random choice, no input, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
