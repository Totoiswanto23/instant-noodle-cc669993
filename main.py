#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes one plain-text sentence describing the single best real-world
upgrade to turn a packet of instant noodles into a restaurant-grade bowl.
"""
import os

ENTRY = (
    "Crack a soft-boiled egg into the broth, swirl in chili crisp and finish "
    "with spring onions, and your fifty-cent noodles suddenly taste like a "
    "fifteen-dollar bowl from a ramen bar."
)

# Reviser pass: gate below enforces the make.fun entry rules (length,
# single line, one sentence) before anything is written to disk.
# Gate (make.fun): /output/entry.txt must be UTF-8 text, 1-180 characters,
# a single line, and not only whitespace. No trailing newline is written.
if not 1 <= len(ENTRY) <= 180:
    raise SystemExit(f"ENTRY must be 1-180 characters, got {len(ENTRY)}")
if "\n" in ENTRY or "\r" in ENTRY:
    raise SystemExit("ENTRY must be a single line (no newline characters)")
if not ENTRY.strip():
    raise SystemExit("ENTRY must not be only whitespace")
if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
    raise SystemExit("ENTRY must be exactly one sentence")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

with open(path, encoding="utf-8") as f:
    back = f.read()
if back != ENTRY:
    raise SystemExit("verification failed: entry.txt does not match ENTRY")

print(f"Wrote {len(ENTRY)} characters to {path}")
