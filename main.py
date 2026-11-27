#!/usr/bin/env python3
"""News-image entry for the make.fun bounty ``news-image-20261127``.

Summarises world news of Friday 27 November 2026 in a single image.

The image (``entry.png``, 1024x1024, shipped next to this file) is a
broadsheet front page, "THE WORLD TODAY - Friday, 27 November 2026",
with six illustrated panels covering six real stories from that day.
The file is JPEG-encoded bytes under the ``entry.png`` name, which the
competition allows: a PNG or a JPEG is told apart by its first bytes.

1. Trump asks Putin to reduce military hostilities in Europe.
2. Hong Kong marks one year since the high-rise fire that killed 168.
3. Houthi strike hits the Saudi Jazan refinery; one worker killed.
4. Russian drones kill 3 in Ukraine; Kyiv's Neptune missiles hit a
   Russian Su-34 base.
5. Israeli strikes kill 10 in Gaza; Iranian drones kill 2 Italians
   in Kuwait.
6. EU leaders fail to agree the 2028-2034 budget.

A footer strip adds: London Tube strike begins, Kim Jong Un inspects
nuclear sites, US storms cut power to 900,000.

How it runs
-----------
    python3 main.py [2026-11-27]

The optional date argument (or the ``MAKEFUN_DATE`` environment
variable) selects the news day; this entry only covers 2026-11-27,
so any other date is rejected. The program writes exactly one file,
``entry.png``, into ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).

Standard library only. No network access, no randomness, no clock
reads: two runs write byte-identical output. Runtime is well under
five minutes.
"""

import argparse
import hashlib
import os
import shutil
import sys

NEWS_DATE = "2026-11-27"

# SHA-256 of entry.png as shipped in this repository. The program
# refuses to emit output that does not match, so a corrupted or
# swapped image can never be submitted by accident.
ENTRY_SHA256 = "adaf4644e234973b0a4e95d817c2fd80564bd94bd00ce550eba964a3b1fd25e1"

STORIES = [
    "Trump asks Putin to reduce military hostilities in Europe.",
    "Hong Kong marks one year since the tower fire that killed 168.",
    "Houthi strike hits the Saudi Jazan refinery; one worker killed.",
    "Russian drones kill 3 in Ukraine; Neptune hits a Su-34 base.",
    "Israeli strikes kill 10 in Gaza; 2 Italians dead in Kuwait.",
    "EU leaders fail to agree the 2028-2034 budget.",
]


def parse_args(argv):
    parser = argparse.ArgumentParser(
        description="Write the 27 November 2026 news image to the output directory."
    )
    parser.add_argument(
        "date",
        nargs="?",
        default=os.environ.get("MAKEFUN_DATE", NEWS_DATE),
        help="news day in YYYY-MM-DD format (default: %(default)s)",
    )
    return parser.parse_args(argv)


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv=None):
    args = parse_args(argv)
    if args.date != NEWS_DATE:
        print(
            "error: this entry only covers %s (got %s)" % (NEWS_DATE, args.date),
            file=sys.stderr,
        )
        return 2

    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("error: entry.png missing next to main.py", file=sys.stderr)
        return 1
    if sha256_file(source) != ENTRY_SHA256:
        print("error: entry.png failed its integrity check", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    if sha256_file(destination) != ENTRY_SHA256:
        print("error: written entry.png failed its integrity check", file=sys.stderr)
        return 1

    size = os.path.getsize(destination)
    print("News day: %s" % NEWS_DATE)
    for story in STORIES:
        print("  - %s" % story)
    print("Wrote %s (%d bytes, sha256 %s)" % (destination, size, ENTRY_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
