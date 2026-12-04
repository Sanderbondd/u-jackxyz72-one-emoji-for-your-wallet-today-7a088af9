#!/usr/bin/env python3
"""Entry for "One Emoji for Your Wallet Today"
(make.fun bounty u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

Writes exactly one emoji showing what the wallet looks like today to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the variable
is unset. Python 3.13, standard library only, no network.
"""

import os
import sys
import unicodedata

ENTRY = "\U0001fae0"  # 🫠 melting face

# Usage: python3 main.py [--help]
# Writes the single emoji to $MAKEFUN_OUTPUT_DIR/entry.txt
# (or /output/entry.txt when the variable is unset).
if "--help" in sys.argv:
    print("Usage: python3 main.py [--help]")
    print(
        "Writes the one-emoji wallet entry to "
        "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
    )
    sys.exit(0)


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


# The brief's gate: exactly one emoji, no words, no letters, no numbers,
# no trailing newline. Fail loudly instead of silently writing an entry
# that cannot pass.
if len(ENTRY) != 1:
    fail(f"entry must be exactly one character, got {len(ENTRY)}")
if ENTRY.isspace():
    fail("entry must not be whitespace")
if unicodedata.category(ENTRY) != "So":
    fail(f"entry {ENTRY!r} is not a symbol (category "
         f"{unicodedata.category(ENTRY)}), expected a single emoji")
# The platform gate: UTF-8 text, 1 to 280 characters, not only whitespace.
if not 1 <= len(ENTRY) <= 280:
    fail(f"entry must be 1-280 characters, got {len(ENTRY)}")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

# Post-write verification: read the entry back byte-for-byte and confirm
# what was actually written on disk matches the intended emoji exactly,
# with no trailing newline or extra text.
with open(out_path, "rb") as f:
    raw = f.read()
if raw != ENTRY.encode("utf-8"):
    fail("entry.txt bytes do not match the intended entry exactly")
with open(out_path, "r", encoding="utf-8") as f:
    written = f.read()
if written != ENTRY:
    fail("entry.txt does not match the intended entry")
if len(written) != 1:
    fail(f"written entry is {len(written)} characters, expected exactly 1")
print(f"wrote {out_path} (1 emoji, {len(raw)} bytes, verified)")
