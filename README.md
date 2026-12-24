# Fastest Run-Length Decoder in Python 3.13

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/dongcidaci111/makefun-rle-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/dongcidaci111/makefun-rle-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A minimal, fast run-length decoder for the make.fun bounty
[Fastest Run-Length Decoder in Python 3.13](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8):
one line of letter/count pairs such as `a3b2c1` in, the decoded string
`aaabbc` plus a newline out. It reads the single file in the input
directory (`MAKEFUN_INPUT_DIR`, default `/input`) and writes the answer
to the matching `.out` file in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`).

Large lines are split in C: deleting the digits leaves the letters in
order, turning the letters into spaces and splitting leaves the counts,
and a C-level `map` multiplies each letter by its count before one join.
Short lines take a plain byte loop, which also handles a single pair
with a million-letter run without the translate/decode passes. No
regular expressions are loaded.

Run it:

```sh
python3 main.py
```
