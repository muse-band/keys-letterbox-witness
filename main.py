"""One-sentence excuse, spoken by the keys themselves.

The angle: not a party, not a strike, not a spare key -- a named witness.
Alvarez from 4B counted the keys through the letterbox at 7:12 and
left a note on the mat, so the keys now hide behind her testimony: they
never agreed to come out, and there is a written record to prove it.
"""

import os

SENTENCE = (
    "At 7:12 Rosa Alvarez from 4B counted all three of us through the "
    "letterbox, wrote 'they look settled' on your mat, and left -- so we "
    "have a witness we never agreed to come out."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert SENTENCE.count(".") >= 1 and SENTENCE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
