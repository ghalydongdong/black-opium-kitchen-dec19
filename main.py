#!/usr/bin/env python3
"""Black Opium-inspired kitchen perfumery, 1000 chars max."""
from pathlib import Path
TEXT = (
"Black Opium's trick is coffee against vanilla; fake it at home in a 10g batch. Base: 7.0g perfumer's alcohol (96%) or fractionated coconut oil. "
"Notes: 0.90g vanilla extract/oil, 0.60g coffee absolute (or strong coffee-infused oil), "
"0.35g jasmine oil, 0.25g orange blossom oil, 0.20g pear fragrance oil, 0.10g pink pepper oil, "
"0.35g patchouli oil, 0.25g cedarwood oil. "
"Steps: 1) Weigh oils into a clean glass vial, darkest first (patchouli, cedar, coffee, vanilla). "
"2) Add florals, pear, pink pepper; swirl 30 seconds. 3) Add alcohol/oil slowly, cap, shake 1 minute. "
"4) Macerate in a dark cupboard 14 days, shaking daily; cure 7 more days before judging. "
"5) Rest 48 hours after any tweak. Safety: patch-test 1 drop on inner elbow, wait 24h; stop if itching/redness. "
"Keep away from eyes, flame, kids; do not ingest; label date and ingredients. "
"Expect coffee-vanilla first, white flowers in the middle, patchouli-cedar last—warm, sweet, close to skin."
)
def build_text():
    text = TEXT.strip()
    for note in ("coffee", "vanilla", "jasmine", "patchouli", "cedar"):
        assert note in text.lower(), note
    assert "14 days" in text and "patch-test" in text
    assert len(text) <= 1000, len(text)
    return text
def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_text(), encoding="utf-8")
if __name__ == "__main__":
    emit()
