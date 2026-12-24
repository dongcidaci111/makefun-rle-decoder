"""Fastest run-length decoder: letter/count pairs in, decoded line out.

Large lines are split in C: deleting the digits leaves the letters in
order, turning the letters into spaces and splitting leaves the counts,
and a C-level map multiplies each letter by its count before one join.
Short lines take a plain byte loop, which also handles a single pair
with a million-letter run without the translate/decode passes. The
input/output directories come from MAKEFUN_INPUT_DIR/MAKEFUN_OUTPUT_DIR
when set, else /input and /output.
"""

import os
from operator import mul

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
with open(inp + "/" + name, "rb") as f:
    d = f.read()

if len(d) < 64:
    letters = tuple(bytes([i]) for i in range(97, 123))
    parts = []
    append = parts.append
    cur = letters[0]
    n = 0
    for b in d:
        if b >= 97:
            if n:
                append(cur * n)
            cur = letters[b - 97]
            n = 0
        elif b >= 48:
            n = n * 10 + b - 48
    append(cur * n)
    append(b"\n")
    with open(out + "/" + name[:-3] + ".out", "wb") as f:
        f.write(b"".join(parts))
else:
    letters = d.translate(None, b"0123456789\n").decode()
    counts = d.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split()
    with open(out + "/" + name[:-3] + ".out", "w") as f:
        f.write("".join(map(mul, letters, map(int, counts))))
        f.write("\n")
