# SMOKE TEST — Listing Coldscan, real runs, 2026-12-25

Every output below is pasted from an actual run of `listingcoldscan.py` on the day it was built. Nothing is mocked. The listings are invented examples.

## Run 1 — three listings: two clean, one with six gaps (exit 1)

```
LISTING COLDSCAN - the cold eye for listings
read 3 listing(s) at the source file
LISTING 1: Brass desk lamp, tested working - no gaps
LISTING 2: BUY THIS CHAIR NOW BEST PRICE
  GAP  NO PICTURE - photos: 0
  GAP  NO PRICE - the first question is unanswered
  GAP  THIN WORDS - description is 3 word(s)
  GAP  NO CONDITION - new or used is never said
  GAP  NO DELIVERY - shipping or pickup never mentioned
  GAP  SHOUTING - the title is all capitals
LISTING 3: Oak bookshelf, tall and solid - no gaps
RESULT: 6 GAP(S) - fix them before a stranger ever sees these
```

Exit code: 1

## Run 2 — an empty listings file: NOT-RUN (exit 2)

```
LISTING COLDSCAN - the cold eye for listings
NOT-RUN: the file holds no listings - nothing was measured
RESULT: NOT-RUN - a checker measuring nothing proves nothing
```

Exit code: 2

## Notes from the build

- The six gap readings: NO PICTURE, NO PRICE, THIN WORDS (under 10 words), NO CONDITION, NO DELIVERY (no shipping/pickup word anywhere), SHOUTING (all-caps title).
- A file holding zero listings reports NOT-RUN - the scan refuses to call nothing clean.
