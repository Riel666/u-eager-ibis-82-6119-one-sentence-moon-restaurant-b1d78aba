#!/usr/bin/env python3
"""Write one original one-sentence restaurant review of the Moon, to
/output/entry.txt.

The review is "The Tuesday Shuttle": The Moon's only restaurant serves a
grey course that tastes of dust in a room where the chairs drift off
mid-bite, the waiter recommends the Earthrise, and I would happily return
— if the shuttle home didn't leave only on Tuesdays. 231 characters,
inside the competition gate of 1-240 characters, plain UTF-8 text, a
single sentence, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = """The Moon's only restaurant serves a grey course that tastes of dust in a room where the chairs drift off mid-bite, the waiter recommends the Earthrise, and I would happily return — if the shuttle home didn't leave only on Tuesdays."""

# The entry review, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY
    assert ENTRY.count(".") == 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
