"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).

The line names Bitcoin, AI and 2027 together, stakes a falsifiable claim
with a dated price threshold, a concrete AI share of spot volume, and a
named event (an AI-run treasury overtaking MicroStrategy as the largest
corporate holder) -- every part of it checkable by a reader in 2027.
"""

import os

LINE = (
    "By June 2027, Bitcoin breaks $200,000 as AI agents drive a third of "
    "spot volume \u2014 and an AI-run treasury overtakes MicroStrategy as "
    "the largest corporate holder."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-180")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single non-padded line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the graded artifact must be exactly
    # the line above, valid UTF-8, one line, 1-180 chars.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match the prediction line")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
