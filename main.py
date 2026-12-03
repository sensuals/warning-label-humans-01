"""Write the warning label to entry.txt.

The label is one plain sentence in the voice of a box warning.
Round 1 ranked the first label 392 of 1667: one gentle beat
lost to labels that stack concrete beats and land a twist.
This label walks the group-chat lie minute by minute: read
at 9:04, a reply typed and deleted at 9:07, then the reply
that finally arrives on Thursday pretending to be new. The
future tense keeps the manual voice of a printed warning:
the box predicts the behaviour instead of reporting it.
"""

import os

ENTRY = (
    "WARNING: This unit will read the group chat at 9:04, "
    "type 'haha' at 9:07, delete it, and reply "
    "'sorry just saw this' on Thursday."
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
