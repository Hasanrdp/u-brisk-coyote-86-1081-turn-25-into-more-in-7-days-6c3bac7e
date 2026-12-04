#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes one 219-character plan to /output/entry.txt. The plan is a door-to-door
car-wash service: it splits the $25 into supplies ($12) and flyers ($13),
names a $20 price per wash, sets a checkable $200 weekly target (10 cars by
Sunday), starts on day one by knocking on doors, and falls back to a $12 price
plus free local-group ads if no car is booked by Tuesday.

The entry is deterministic: the same bytes are written on every run, and the
program checks them against the pinned SHA-256 and byte count before it
reports success, so a changed output fails loudly instead of being graded.
"""

import hashlib
import os
import sys

# The entry line: one plan, 219 characters, no trailing newline. The gate counts
# every character in the file, so the line is written exactly as pinned: no
# trailing newline, no extra whitespace, nothing the judge did not see.
ENTRY = (
    "Spend $12 on soap, sponge and bucket and $13 on 200 flyers: "
    "knock on doors today offering $20 car washes, target 10 cars = "
    "$200 by Sunday; if zero bookings by Tuesday, cut to $12 and post "
    "free ads in three local groups."
)

# Pinned expected output: SHA-256 and byte count of ENTRY encoded as UTF-8.
EXPECTED_SHA256 = "b93122eb43e1d0b6b0e9e19bbdc745adbbec33c321be69fd8a8f35a091bac2cf"
EXPECTED_BYTES = 219
MAX_CHARS = 240


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} characters, outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"byte count {len(data)} != pinned {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 {digest} != pinned {EXPECTED_SHA256}", file=sys.stderr)
        return 1

    with open(path, "wb") as handle:
        handle.write(data)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("round-trip check failed: file differs from pinned bytes", file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(ENTRY)} characters, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
