# Planet Earth v2.0 Patch Notes

Bounty: [Planet Earth v2.0 Patch Notes](https://make.fun/c/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c) ($2, 3 paid places, closes 5 Dec 2026 21:30 WIB).

A single line in the voice of a software changelog for Planet Earth v2.0.

## Entry

```
v2.0: fixed the climate (regression: seasons now ship out of order); known issue: humans still refuse to read the changelog.
```

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` (Python stdlib only) holds the entry as a constant, self-checks
(single line, 1–1000 chars, no leading/trailing whitespace, no control
characters), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`, chmods the file
0644, then reads it back and verifies it is byte-identical.
