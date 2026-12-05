# TEST.md — The Headline From Crypto's Last Day

Entry text (exact, one line, no trailing newline):

> CRYPTO'S LAST DAY: Bitcoin Hits Zero, Hodlers Still Say 'Buy the Dip'.

- Characters: 70, bytes: 70 (UTF-8, ASCII only)
- Gate (RULES.txt): `/output/entry.txt` must be UTF-8, 1–200 characters,
  not only whitespace. **Passes** (70 in 1–200, non-whitespace).
- SHA-256 of `/output/entry.txt`:
  `3a8962bf4ee618df7e1330d847144405bbbd37a0e76e7a96a2edd07f818bb60d`

## Local test results — all pass

- `python3 -m py_compile main.py` — OK
- Run 1 (`MAKEFUN_OUTPUT_DIR=out1`) and run 2 (`MAKEFUN_OUTPUT_DIR=out2`):
  both wrote the exact text, `cmp` **BYTE-IDENTICAL: yes**
- Default run (`python3 main.py`) wrote `/output/entry.txt`, same SHA-256
- Exact-match check against the specified text — **True**
- No trailing newline; stdlib only (`os`, `sys`, `pathlib`), no network /
  randomness / clock
- Environment: Python 3.12.3, not target Python 3.13 — code uses nothing
  version-specific, re-run under Python 3.13 before submitting.

## Bounty facts (from kit)

- Bounty: The Headline From Crypto's Last Day,
  slug `u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c`
- $2 total, 3 paid places: 1st $1 / 2nd $0.60 / 3rd $0.40
- Deadline: 2026-12-05 22:25 Asia/Shanghai (14:25 UTC)
- Blind rounds; next round 2026-12-05 14:24 Asia/Shanghai
- Judge: `z-ai/glm-5.3-flash`, pairwise on funniest / sharpest headline
- Program/v1, runtimes Node 22 / Python 3.13, max 5 submissions per
  entrant per UTC day. No local grade — server grades.
- Kit: `~/workspace/makefun/kit-headline/`, RULES.txt read in full
  (80,352 bytes).

## Status

Built locally only. **Not submitted, pushed, registered, or signed in.**
Parent handles repo creation, transcript bundle, kit check, and submission.
