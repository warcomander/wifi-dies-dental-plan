"""Backup plan, one sentence, written to the grader output file.

Premise: the Wi-Fi dies completely, so the narrator takes a job
next door purely for the guest password — and then stays twenty
years for the dental plan. The joke is the life commitment that
grows out of a petty outage workaround, and the punch sits in
the final words so it reads cleanly aloud and repeats easily.
"""

import os

# The entry text itself: 109 characters, a single sentence, well
# inside the 1-240 character gate, with no link, account name,
# personal detail or file reference anywhere in it.
ENTRY_TEXT = (
    "When the Wi-Fi dies, I take a job next door for the guest "
    "password and stay twenty years for the dental plan."
)

# Where the harness expects the finished text to land.
DESTINATION = "/output/entry.txt"

# Gate limits published in the competition rules.
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 240


def validate(text):
    """Check the text against every stated limit before writing."""
    length = len(text)
    if length < SHORTEST_ALLOWED or length > LONGEST_ALLOWED:
        raise ValueError("length outside the 1-240 gate: %d" % length)
    if text != text.strip():
        raise ValueError("leading or trailing whitespace is not allowed")
    if "\n" in text or "\r" in text:
        raise ValueError("the entry must be exactly one line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("the entry must be one sentence, full stop last")
    lowered = text.lower()
    for banned in ("http", "www.", "@"):
        if banned in lowered:
            raise ValueError("no links or account names: %s" % banned)
    return text


def emit(text, destination=DESTINATION):
    """Validate, create the output folder, and write UTF-8 text."""
    checked = validate(text)
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    stream = open(destination, "w", encoding="utf-8", newline="\n")
    try:
        stream.write(checked)
    finally:
        stream.close()
    return checked


def run():
    """Entry point used by the sandbox harness.

    Kept deliberately tiny: all checking lives in validate() and
    all file handling in emit(), so this stays a one-line call
    that cannot drift away from the tested behaviour above.
    """
    written = emit(ENTRY_TEXT)
    assert written == ENTRY_TEXT
    return written


if __name__ == "__main__":
    run()
