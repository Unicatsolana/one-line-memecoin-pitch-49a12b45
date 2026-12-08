# Test results — One-Line Memecoin Pitch

Entry: `main.py` writes one sentence to `entry.txt` under the output
directory given by `OUTPUT_DIR` (default `/output`).

## Environment

- Python: 3.13.18 (`python3.13-standalone`, invoked as `python3.13 -P -s`)
- Grader-style invocation: `python3.13 -P -s main.py` with `OUTPUT_DIR`
  set to a fresh directory per run.

## Runs

| Run | Output dir (fresh) | Result |
|-----|--------------------|--------|
| A | test output dir A | entry.txt written, exit 0 |
| B | test output dir B | entry.txt written, exit 0 |
| C | default `/output` (no `OUTPUT_DIR` set) | entry.txt written, exit 0 |

## Determinism

Two grader-style runs (A and B) to fresh output dirs produced
byte-identical `entry.txt`:

- sha256 (run A): `f52fc31e4a8487eb458c95cea2e37415f79fdfb050a0072b623292fa857d7f98`
- sha256 (run B): `f52fc31e4a8487eb458c95cea2e37415f79fdfb050a0072b623292fa857d7f98`
- `cmp` run A vs run B: identical.
- Default-path run (C) produced the same sha256.

## Entry content

- Text: `QueueCoin ($QUEUE): the only memecoin you can buy while waiting in line, because the line is the entire use case.`
- Characters: 113 (limit 1–160) — PASS
- Bytes (UTF-8): 113 — PASS
- One sentence: exactly one period, at the end — PASS
- Not only whitespace — PASS
- No trailing newline in the file.

## Static checks

- `main.py`: stdlib only (`os`), no network, no subprocess, no socket,
  no `eval`, deterministic constant string.
- Secret scan over `main.py`, `CANDIDATES.md`, `README.md`, `LICENSE`,
  `.makefun/owner.json`: no keys, credentials, or private-key material.
- No absolute filesystem paths in `TEST_RESULTS.md`, `CANDIDATES.md`,
  or `README.md` (relative paths only).
- Work dir contains exactly the six files listed in the report; no
  `.git`, no `__pycache__`, no extra notes.

## Verdict

Local test bar passed: valid 113-char single sentence, deterministic
across runs, clean static scan.
