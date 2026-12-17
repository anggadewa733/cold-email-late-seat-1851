"""Cold email formula entry: writes entry.txt for the make.fun judge."""

import os
from pathlib import Path

ENTRY = """Fill once: [Name][Company][trigger][pain][peer][product]
SUBJECTS: 1 [Name], saw [trigger] 2 [Company]: [pain]? 3 quick teardown 4 [peer] cut [pain] 32% 5 reply SEND?
OPENER: [Name] — saw [trigger; quote exact line]. Most [role]s then hit [pain] before [deadline].
PEER PROOF: [same-size peer] cut [pain] 32% in 6 weeks with [product: one-line how], no rip-and-replace.
CTA: Want [Company]'s 3-line teardown? Reply SEND — no call, no deck.
P.S. Wrong person? Reply one name; I'll close the loop.
EXAMPLE: 'Maya — saw Acme opened Austin; ops then drown in handoffs. Northwind cut handoffs 32% in 6 weeks auto-routing. Reply SEND for Acme's teardown?'
DAY-3: [Name], one free fix: [specific fix]. Want the other two? Reply SEND.
DAY-8 BREAKUP: Close this, [Name]? Reply CLOSE and I stop; SEND if [pain] still matters.
RULES: verify trigger 30s, quote exactly; plain text, no links/images; avoid free/guarantee/act now; Tue-Thu 8-10am local; one reply word; stop on any no."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
