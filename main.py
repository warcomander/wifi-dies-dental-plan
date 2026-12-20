"""Write the one-sentence Wi-Fi backup plan to the grader output file."""

import os

SENTENCE = (
    "When the Wi-Fi dies, I take a job next door for the guest "
    "password and stay twenty years for the dental plan."
)
OUTPUT_PATH = "/output/entry.txt"


def check_sentence(text: str) -> None:
    """Refuse to ship anything outside the one-sentence gate."""
    if not 1 <= len(text) <= 240:
        raise ValueError(f"sentence is {len(text)} characters, gate is 1-240")
    if text.strip() != text or "\n" in text:
        raise ValueError("sentence must be one clean line")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("sentence must end with its only full stop")


def main() -> None:
    check_sentence(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
