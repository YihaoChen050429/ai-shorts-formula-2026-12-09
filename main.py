#!/usr/bin/env python3
"""Best AI Shorts Formula entry generator.

Writes a lock-hook, caption and retention formula to
output/entry.txt locally and to /output/entry.txt
in the make.fun sandbox.
"""

import os
import sys


def shorts_formula():
    """Return the formula text, under 1000 characters.

    One hook, one caption system, one retention beat every 5s,
    then a loop ending that asks the viewer to come back.
    """
    hook = 'Hook in 1s: "My AI farmed a testnet while I slept'
    hook += " - here's what it earned.\""
    caption = " Caption every word on screen, 3 words max per line,"
    caption += " highlight the number."
    retention = " Retention: one surprise every 5s - balance jump,"
    retention += " failed trade, funny AI mistake."
    lock = " Same voice, same lo-fi beat, same 9:16 frame."
    ending = ' End on a loop: "Would you let it run tonight?"'
    ending += " + comment prompt."
    test = " Test 3 hooks, keep the one with the highest 3s hold."
    return hook + caption + retention + lock + ending + test


def main():
    text = shorts_formula().strip()
    if not text or len(text) > 1000:
        print("bad entry length", file=sys.stderr)
        return 1
    for path in ("output/entry.txt", "/output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError:
            continue
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
