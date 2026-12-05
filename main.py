#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes a single sales line to /output/entry.txt: a dead-straight pitch
for SPF 100 sunscreen sold to a vampire — the person who needs it least.
The offer names the product and its price, gives a reason a buyer could
act on, and lets the laugh land in the last few words.
"""

from pathlib import Path

LINE = (
    "SPF 100 sunscreen, just $9.99 a bottle \u2014 because even vampires "
    "deserve a beach day without bursting into flames."
)


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-blank line")
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry line fails the 1-199 char gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} chars to {out}")


if __name__ == "__main__":
    main()
