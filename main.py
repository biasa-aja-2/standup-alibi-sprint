"""Standup Alibi Sprint — a make.fun entry.

The alibi lands because the excuse defeats itself with logic: the
VPN moved the speaker to a timezone where standup already happened
yesterday, so — by the alibi's own reasoning — attendance already
happened and there is nothing to miss. Concrete detail (VPN,
timezone, yesterday), one breath, and a payoff that arrives inside
the sentence. This program writes that single line to entry.txt
using the standard library only, so the sealed gate can read it
back byte for byte.
"""

import os
import sys

ALIBI = (
    "Sorry I missed standup, my VPN dropped me in a timezone where "
    "it already happened yesterday, so technically I attended it."
)

MAX_CHARS = 180


def acceptable(text):
    if not text or text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if len(text) > MAX_CHARS:
        return False
    return all(c.isprintable() for c in text)


def main():
    if not acceptable(ALIBI):
        sys.exit("alibi fails the gate: not 1-180 printable chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ALIBI)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ALIBI or not acceptable(written):
        sys.exit("read-back mismatch: entry.txt is not the alibi")
    print("wrote %d chars to %s (gate: 1-%d printable chars)" % (len(ALIBI), path, MAX_CHARS))


if __name__ == "__main__":
    main()
