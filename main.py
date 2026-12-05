# One emoji for the market today: a roller coaster. BTC plunged ~430 points,
# stopped the shorts out, then ripped ~1,580 straight back up in the same
# evening — down, up, everyone thrown around. The whole day in one glyph.
import os

EMOJI = "\U0001F3A2"  # 🎢 ROLLER COASTER — U+1F3A2, 1 character, 4 bytes UTF-8

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(EMOJI)
