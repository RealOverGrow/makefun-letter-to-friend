"""Letter to a friend after her first crypto mistake.

Writes one short, warm letter to /output/entry.txt.
Gate (from the kit brief, competition.yaml): the entry must be UTF-8 text
of 1 to 700 characters, not only white space. The program asserts the gate
before writing, so a bad length fails loudly instead of shipping invalid.
"""
import os

LETTER = (
    "Dear Maya,\n"
    "\n"
    "I still picture you at 11:40 p.m. on May 9, 2022, buying 40 LUNA at "
    "$87 \u2014 $3,480 of your savings \u2014 and writing it in pencil on "
    "page 14 of that little blue notebook. By Friday it was worth $4, and "
    "you sold your bike the next week to make rent. I know the bike hurt "
    "more than the money. You called me at 2 a.m. that Friday, and I had "
    "no words then. I have one now.\n"
)

LETTER += (
    "\n"
    "Here is the thing to keep: a price is not a promise. You were not "
    "careless; you trusted a number to stay put, and numbers never "
    "promised that.\n"
    "\n"
    "So keep the notebook. Erase the $87, write that line underneath in "
    "the same pencil, and keep going. Page 14 is not the end of the book, "
    "and the next page is blank.\n"
    "\n"
    "Love, Den"
)


def main():
    # Gate: 1-700 characters, not only whitespace (kit brief, verbatim).
    text = LETTER
    assert isinstance(text, str)
    assert 1 <= len(text) <= 700, f"gate fail: length {len(text)}"
    assert text.strip(), "gate fail: entry is only whitespace"
    text.encode("utf-8")  # gate fail if not valid UTF-8
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
