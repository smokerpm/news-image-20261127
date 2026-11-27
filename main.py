#!/usr/bin/env python3
"""The World Today — 27 November 2026.

make.fun news-image-20261127 entry: writes the front-page image for
Friday 27 November 2026 to the output directory.

The image sits beside this program as entry.png: a broadsheet front
page with six panels (Trump and Putin, the Hong Kong fire
anniversary, the Jazan refinery strike, drones over Ukraine,
Gaza and Kuwait, the EU budget) plus a footer strip (the Tube
strike, Kim's nuclear inspection, the US storms). The file holds
JPEG data under a .png name, which the contest allows.

Usage:
    python3 main.py [2026-11-27]

Only the day above is accepted. The program copies entry.png to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output), checking the
file's SHA-256 before and after the copy so a damaged image can
never be submitted by accident. Pure standard library, no
network, no clock, no random input: repeated runs write
identical bytes.
"""

import hashlib
import os
import shutil
import sys

DAY = "2026-11-27"
IMAGE = "entry.png"
DIGEST = "adaf4644e234973b0a4e95d817c2fd80564bd94bd00ce550eba964a3b1fd25e1"
HEADLINES = (
    "Trump urges Putin to ease the fighting in Europe.",
    "Hong Kong marks a year since the tower fire that killed 168.",
    "Houthi strike on the Saudi Jazan refinery kills one worker.",
    "Drones kill three in Ukraine; a Neptune missile hits a Su-34 base.",
    "Ten die in Gaza strikes; two Italians die in Kuwait.",
    "EU leaders leave the 2028-2034 budget without a deal.",
)


def digest_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1 << 16)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def run(argv):
    if len(argv) > 1 and argv[1] in ("-h", "--help"):
        print("usage: python3 main.py [2026-11-27]")
        print("writes the 27 November 2026 news image to $MAKEFUN_OUTPUT_DIR")
        return 0
    day = argv[1] if len(argv) > 1 else os.environ.get("MAKEFUN_DATE", DAY)
    if len(argv) > 2:
        return fail("expected at most one date argument")
    if day != DAY:
        return fail("this entry only covers " + DAY + " (got " + day + ")")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE)
    if not os.path.exists(src):
        return fail(IMAGE + " is missing next to main.py")
    if digest_of(src) != DIGEST:
        return fail(IMAGE + " failed its integrity check")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, IMAGE)
    shutil.copyfile(src, dst)
    if digest_of(dst) != DIGEST:
        return fail("the written " + IMAGE + " failed its integrity check")
    print("News day: " + DAY)
    for line in HEADLINES:
        print("  - " + line)
    print("Wrote " + dst + " (%d bytes, sha256 %s)"
          % (os.path.getsize(dst), DIGEST))
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv))
