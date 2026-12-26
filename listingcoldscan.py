#!/usr/bin/env python3
"""LISTING COLDSCAN - the cold eye for sale listings.

Coldscan reads posts with a stranger's eyes. Listing Coldscan does the
same job for things offered for sale. A stranger deciding whether to
message you gives a listing about three seconds, and bounces off the
same gaps every time:

  NO PICTURE     - nothing to look at; the stranger scrolls past
  NO PRICE       - the first question unanswered, so they ask someone
                   else instead
  THIN WORDS     - a description too short to trust (under 10 words)
  NO CONDITION   - new? used? the stranger will not guess
  NO DELIVERY    - shipping or pickup never mentioned
  SHOUTING       - a title in ALL CAPS reads as a warning, not an offer

The scan reads listings from a file - exported, copied, or written by
hand - and flags every gap per listing, with the evidence. A file with
no listings in it reports NOT-RUN: a checker measuring nothing proves
nothing. It reads and reports; it never edits a listing.

Usage:
  python3 listingcoldscan.py LISTINGS.json

LISTINGS.json - a list of listings:
  [{"title": "...", "price": 25.00, "description": "...",
    "photos": 3, "condition": "Used - good",
    "delivery": "Ships in 2 days"}, ...]

Exit codes: 0 = CLEAN (no gaps), 1 = gaps found, 2 = NOT-RUN.
Pure standard library. No network.
"""

import json
import sys

DELIVERY_WORDS = ("ship", "deliver", "pickup", "pick up", "meet",
                  "postage", "collection")


def as_text(value):
    """A listing field as text: strings pass through, nothing becomes
    an empty string, anything else is written out as it reads."""
    if isinstance(value, str):
        return value
    if value is None:
        return ""
    return str(value)


def scan(listing):
    gaps = []
    title = as_text(listing.get("title", ""))
    description = as_text(listing.get("description", ""))
    if not listing.get("photos"):
        gaps.append("NO PICTURE - photos: %s" % listing.get("photos", 0))
    if not listing.get("price"):
        gaps.append("NO PRICE - the first question is unanswered")
    word_count = len(description.split())
    if word_count < 10:
        gaps.append("THIN WORDS - description is %d word(s)" % word_count)
    if not listing.get("condition"):
        gaps.append("NO CONDITION - new or used is never said")
    haystack = (title + " " + description + " "
                + as_text(listing.get("delivery"))).lower()
    if not any(word in haystack for word in DELIVERY_WORDS):
        gaps.append("NO DELIVERY - shipping or pickup never mentioned")
    letters = [char for char in title if char.isalpha()]
    if len(letters) >= 8 and all(char.isupper() for char in letters):
        gaps.append("SHOUTING - the title is all capitals")
    return gaps


def not_run(reason):
    """The NOT-RUN report: header, the reason, the RESULT line.
    Returns the NOT-RUN exit code."""
    print("LISTING COLDSCAN - the cold eye for listings")
    print("NOT-RUN: %s" % reason)
    print("RESULT: NOT-RUN - a checker measuring nothing proves nothing")
    return 2


def main(argv):
    if len(argv) != 2:
        print("usage: listingcoldscan.py LISTINGS.json")
        return 2
    try:
        listings = json.load(open(argv[1]))
    except Exception as exc:
        return not_run("could not read the listings file (%s)" % exc)
    if not isinstance(listings, list) or not listings:
        return not_run("the file holds no listings - nothing was measured")
    print("LISTING COLDSCAN - the cold eye for listings")
    print("read %d listing(s) at the source file" % len(listings))
    total = 0
    for i, listing in enumerate(listings, 1):
        if not isinstance(listing, dict):
            total += 1
            print("LISTING %d: (not a listing)" % i)
            print("  GAP  NOT A LISTING - this entry is %s, not a "
                  "listing object" % type(listing).__name__)
            continue
        gaps = scan(listing)
        label = listing.get("title") or "(untitled)"
        if gaps:
            total += len(gaps)
            print("LISTING %d: %s" % (i, label))
            for gap in gaps:
                print("  GAP  %s" % gap)
        else:
            print("LISTING %d: %s - no gaps" % (i, label))
    if total:
        print("RESULT: %d GAP(S) - fix them before a stranger ever sees "
              "these" % total)
        return 1
    print("RESULT: CLEAN - every listing carries what a stranger needs")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
