#!/usr/bin/env python3
"""ETH tomorrow: one sharp, falsifiable price call.

Assembles the call from its three named parts (direction, catalyst,
invalidation) so each part stays checkable on its own, then writes the
two-sentence call to /output/entry.txt. Standard library only, no
network, no randomness: repeated runs produce identical bytes.
"""

import os

DIRECTION = "Short"
CATALYST = "the Fed's hawkish dots \u2014 two more hikes signalled for 2027"
SETUP = "keep risk off after the $1,510 rejection, so ETH fades toward $1,450"
INVALIDATION = "Wrong if ETH closes above $1,540"


def build_call() -> str:
    first = f"{DIRECTION} ETH into tomorrow: {CATALYST} — {SETUP}."
    return f"{first} {INVALIDATION}."


def main() -> None:
    call = build_call()
    if not 1 <= len(call) <= 240:
        raise ValueError(f"call must be 1-240 characters, got {len(call)}")
    if call.count(".") != 2:
        raise ValueError("call must be exactly two sentences")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(call)


if __name__ == "__main__":
    main()
