# LISTING COLDSCAN — the cold eye for sale listings

*Technical name: Cold-read heuristic evaluation for listings.*

![Listing Coldscan](listing-coldscan.png)


Part of **The Jacket** (David Morales, 2026).

**The family — one system, every piece on its own page:**

- [The Jacket](https://github.com/figuredave/the-jacket-muse) — the whole system these pieces came from
- [Grid Judge](https://github.com/figuredave/grid-judge) — see the exact thumbnail tile phones serve, pass or fail, before you post
- [Never-Twice Bank](https://github.com/figuredave/never-twice-bank) — a content bank that refuses duplicates by record — nothing the same twice
- [Proof Pack Builder](https://github.com/figuredave/proof-pack-builder) — packs the screenshot proof behind a claim, stamped with address and time
- [Profile Doctor](https://github.com/figuredave/profile-doctor) — reads a public profile with cold eyes and flags what a stranger cannot find
- [Receipt Checker](https://github.com/figuredave/receipt-checker) — checks a listing's claims against the source record before money moves
- [Marketplace Runner](https://github.com/figuredave/marketplace-runner) — one product to every marketplace, each venue's own rules, at a human pace
- [Town Crier](https://github.com/figuredave/town-crier) — one announcement fitted to every platform, scheduled like a person, not a machine
- [Served-Page Checker](https://github.com/figuredave/served-page-checker) — reads the page the public is actually served, never the settings copy
- [Handover Diary](https://github.com/figuredave/handover-diary) — the never-trimmed honest record a replacement inherits

## The law it comes from

Cold people join what they can relate to — and buy what they can see.

A stranger gives a listing about three seconds. In those seconds they
are not reading your intentions; they are looking for the picture, the
price, the condition, and how the thing reaches them. Every one of
those that is missing is a reason to scroll on to the next seller, and
the seller never hears why. Coldscan reads posts with a stranger's
eyes. Listing Coldscan is the same cold eye, pointed at things for
sale — before the stranger ever sees them.

## What it does

You give it a file of listings. For each one it takes six readings:

| Reading | The gap it flags |
|---|---|
| PICTURE | No photos at all — nothing to look at |
| PRICE | No price — the first question unanswered |
| WORDS | A description under 10 words — too thin to trust |
| CONDITION | New or used never said |
| DELIVERY | Shipping or pickup never mentioned anywhere |
| SHOUTING | A title in ALL CAPS, which reads as a warning |

Every gap is printed under its listing with the evidence. A file with
no listings in it reports **NOT-RUN**: *a checker measuring nothing
proves nothing* — an empty scan is not a clean scan.

## How to run it

You need Python 3. Nothing to install.

```sh
python3 listingcoldscan.py LISTINGS.json
```

The file is a list of listings with `title`, `price`, `description`,
`photos`, `condition` and `delivery` fields. A worked sample with three
listings (two clean, one failing all six readings) ships in this
folder. Example output:

```
LISTING 2: BUY THIS CHAIR NOW BEST PRICE
  GAP  NO PRICE - the first question is unanswered
```

Exit codes: `0` = CLEAN, `1` = gaps found, `2` = NOT-RUN.

## What it does NOT do

- **It does not fetch listings.** The file is supplied by you —
  exported, copied, or written by hand. No accounts, no scraping.
- **It does not judge the thing or the price.** It checks that a
  stranger can *find* the facts. Whether the lamp is worth the money
  is a human call.
- **It does not edit.** It reports gaps; fixing the listing is your
  job, or your Muse's, with your say-so.

## Where it sits in the Jacket

Coldscan watches the posts; Profile Doctor watches the door. Listing
Coldscan watches the shelf — the same three seconds a stranger gives
you, taken in advance, while there is still time to fix what fails.
