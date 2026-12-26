# makefun-rle-decoder

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/2479553841/makefun-rle-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/2479553841/makefun-rle-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A fast, dependency-free run-length decoder for the make.fun
"Fastest Run-Length Decoder in Python 3.13" bounty.

## What it does

`main.py` reads `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR/<id>.in`), decodes the
single line of `<letter><count>` pairs, and writes the decoded bytes plus exactly
one LF to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR/<id>.out`).

The decoder uses only the standard library (`os`) and works on bytes throughout:

- letters are extracted with one `bytes.translate(..., delete=...)` call;
- counts are extracted by translating letters to spaces and calling `split()`;
- counts 1-13 are resolved through a small token-to-run dictionary;
- larger counts fall back to one letter-byte multiplication each;
- one `b''.join` builds the answer and one binary write emits it.

It never reads stdin, prints to stdout, uses the network, or chmods the output
directory.

## Run

```sh
MAKEFUN_INPUT_DIR=/path/to/in MAKEFUN_OUTPUT_DIR=/path/to/out python3 -P -s main.py
```

Without the environment variables it uses `/input` and `/output`.

## Result

The kit's local grader passes all six public cases with a score of 100. See
`DONE.md` for measured timings and the exact check output.
