"""Planet Earth v2.0 Patch Notes — make.fun bounty entry.

Writes the single-line changelog entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), then reads it back and verifies it is
byte-identical. Python standard library only.
"""

import os
import sys

ENTRY = (
    "v2.0: fixed the climate (regression: seasons now ship out of order); "
    "known issue: humans still refuse to read the changelog."
)


def self_check(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(entry) <= 1000:
        raise ValueError("entry must be 1-1000 characters")
    if any(ord(c) < 0x20 for c in entry):
        raise ValueError("entry must not contain control characters")


def main() -> int:
    self_check(ENTRY)
    # Guard: an empty MAKEFUN_OUTPUT_DIR (e.g. exported but unset in a
    # shell) must fall back to the default instead of failing on a
    # relative/empty path.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        raise RuntimeError("read-back verification failed: bytes differ")
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
