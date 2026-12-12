# The Letter Maya Needs After Her First Crypto Mistake

[![make.fun](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![Rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/RealOverGrow/makefun-letter-to-friend/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![Reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/RealOverGrow/makefun-letter-to-friend/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A short, warm letter to a friend who has just made her first crypto mistake —
one honest lesson, real encouragement, and nothing else. Entry for the
[make.fun bounty](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
"Write the Letter a Friend Needs After Their First Crypto Mistake" ($2.01).

## The letter

The entry program (`main.py`) writes this letter to `/output/entry.txt`
(694 characters — inside the 1–700 character gate):

> Dear Maya, I still picture you at 11:40 p.m. on May 9, 2022, buying 40 LUNA
> at $87 — $3,480 of your savings — and writing it in pencil on page 14 of
> that little blue notebook. By Friday it was worth $4, and you sold your bike
> the next week to make rent. I know the bike hurt more than the money. You
> called me at 2 a.m. that Friday, and I had no words then. I have one now.

> Here is the thing to keep: a price is not a promise. You were not careless;
> you trusted a number to stay put, and numbers never promised that.
>
> So keep the notebook. Erase the $87, write that line underneath in the same
> pencil, and keep going. Page 14 is not the end of the book, and the next
> page is blank.
>
> Love, Den

## Why this shape

- **To a named person, not to myself.** Maya is the friend; the letter speaks
  to her, not about her.
- **A physical ritual object.** The little blue notebook — trades written in
  pencil, erasable — is something Maya touches. The eraser is the turn: the
  mistake can be crossed out without tearing the page.
- **A real trade, not a generic loss.** 40 LUNA at $87, May 9, 2022, 11:40 p.m.,
  $3,480 of savings, worth $4 by Friday — the LUNA collapse is a real event
  with exact figures.
- **A second-beat consequence.** She sold her bike the next week to make rent;
  the bike hurting more than the money is the emotional anchor.
- **One lesson only.** "A price is not a promise." Nothing else is taught.
- **An ending to hold on to.** Page 14 is not the end of the book, and the next
  page is blank — she is steadier and willing to keep going.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (694 characters)
```

`main.py` asserts the gate (UTF-8, 1–700 characters, not only whitespace)
before writing, and writes only to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
