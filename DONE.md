# DONE — makefun-rle-decoder

Build-only task: nothing was submitted, pushed, bundled, deployed, or paid for.

## What was made

Files in this repository root:

- `main.py` — the entry; Python 3.13, standard library only (`os` only), bytes in,
  bytes out;
- `README.md` — the three live make.fun badges, each linked to the bounty page;
- `LICENSE` — MIT;
- `DONE.md` — this file.

Decoder in one line: delete digits and LF from the input with `bytes.translate`, map
letters to spaces and `split()` the counts, look up counts 1–13 in a token-to-run
dictionary, fall back to `letter_byte * count` for larger counts, append one LF, and
`b''.join` once before one binary write. It honors `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` and falls back to `/input` / `/output`. It never chmods the
output directory, reads stdin, prints, or uses the network.

## How to try it

From this directory:

```sh
mkdir -p /tmp/in /tmp/out && printf 'a3b2c1\n' >/tmp/in/x.in \
  && MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py \
  && od -An -c /tmp/out/x.out
```

Expected: `a a a b b c \n`.

For the full local check (public examples, hidden-like cases, edge cases), run
`python3 ../bench/check.py` from the build workspace; `bench/` is development scratch
and is not part of this repository.

## What was checked

- `python3 bench/check.py` — all passed:
  - all 6 public examples byte-for-byte (sizes 7, 15, 1,000,001, 13,482, 523,209,
    1,000,001);
  - 9 hidden-like cases matching the nine published shapes, compared with a separate
    simple byte-walking decoder;
  - `a2a3`, single `z`, all 26 letters, counts with zeros and mixed widths, 100,000
    pairs of count 1, one pair of count 1,000,000, 100,000 pairs decoding to 1,000,000
    letters;
  - missing final LF and double LF (invalid inputs, but handled without crashing);
  - same result when run from `entry/`, from `bench/`, and from `/tmp/opencode`;
  - no stdout or stderr output.
- Kit `grade-local` (process driver) from the task output directory:

  ```sh
  node kit/cli/makefun.mjs grade-local --kit kit --bot entry --driver process
  ```

  Result: `status finished`, `scores {"passed":1,"score":100,"tests_passed":6,
  "tests_total":6}`, `checks 100 of 100 points over 6 checks`, and
  `L1 regrade reproduced byte for byte`.
- Repository checks: only the four source/text files above; `entry/` is a few KiB, far
  below 1 MiB; no binary, generated, lock, or compiled file; no `ctypes`, `_ctypes`,
  `cffi`, `ExtensionFileLoader`, `create_dynamic`, or `.so` string in `main.py`; MIT
  license; the three badge URLs are exactly the ones in `TASK.md`, with no placeholders.

## Measured local timing (not the grader)

`bench/timing.py`, Python 3.13.5, child user+system CPU via `getrusage`, median of 9–21
runs, minus a do-nothing Python entry run beside it:

| case | input bytes | entry CPU | net CPU |
|---|---:|---:|---:|
| public p1-practice | 157,380 | 21.6 ms | 10.8 ms |
| public p2-large | 200,792 | 24.0 ms | 12.4 ms |
| hidden-like `few` (slowest) | 224,911 | 26.8 ms | 16.1 ms |
| hidden-like `zeros` (fastest) | 145,897 | 21.9 ms | 9.9 ms |

- Null-program median: about 10.3–12.0 ms.
- Large-case wall time observed: worst 44 ms; no case near the 1.3 s cap.
- Nine hidden-like cases plus p1/p2: entry 0.2646 s CPU total, null 0.1217 s, net
  0.1429 s.
- The current token-dictionary core is about 15% faster than the earlier int-table core
  on the same local cases (about 4.62 ms versus 5.44 ms median core).

## What is uncertain or was not run

- Hidden tests are sealed and unavailable; the synthetic cases follow the published
  shapes. The decoder itself is general for valid input.
- Local Python is 3.13.5; the grader image is Python 3.13.17. The operations used are
  stable across patch releases, but exact timings will differ.
- `grade-local` ran with `--driver process` (local node v22.23.3), not docker or the
  server's node v26.13.1. The kit reported that this changes `result_sha256` but not the
  entry's runtime or score; all six cases still passed. Docker was not needed.
- The fallback to literal `/input` and `/output` when the environment variables are
  unset was not executed, because those paths do not exist here and this build must not
  create anything outside its own folder. The code uses the documented fallback
  expression directly.
- Repository creation, README About, bundling and submission are still Muse's work; none
  of that happened in this run.
