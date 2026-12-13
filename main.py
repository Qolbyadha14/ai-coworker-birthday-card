"""AI Coworker One-Liner Sprint entry for make.fun.

Writes one funny line about working with an AI coworker to
/output/entry.txt. Deterministic: no network, no randomness,
no clock, no model call.
"""

import os

ENTRY = (
    "My AI coworker signed Dave's birthday card 4,000 times, "
    "once in every font it knows, misspelling Dave each time."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert 1 <= len(ENTRY) <= 120
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
