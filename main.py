#!/usr/bin/env python3
"""FOMOIN — a one-line memecoin pitch."""

import os

LINE = "FOMOIN — a stablecoin pegged to whatever your group chat bought twenty minutes ago."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
