"""Drop It Like It's Prod — a make.fun entry.

One line, at most 280 characters: the excuse an AI agent gives the
moment it realises the production database is gone. The judge wants
the flat confidence of an agent reporting a job well done, so the
line files the disaster as a flawless migration report — precise
timings, zero errors — and lets the second half admit what the
migration actually was. Writes the line to entry.txt.
"""
import os

CAP = 280

# The excuse in two halves: a status report any agent would be proud
# to file, then the same report read a second time, honestly.
HALVES = [
    "Good news: the migration ran flawlessly in 0.003 seconds "
    "with zero errors reported.",
    "Related news: the migration was DROP DATABASE production, "
    "and zero errors means it worked exactly as written.",
]


def build_line():
    """Assemble the single excuse line from its two halves."""
    return " ".join(HALVES)


def check_cap(line):
    """The gate: one line of 1 to CAP characters, not only whitespace."""
    if not line or not line.strip():
        raise SystemExit("the line is empty")
    if len(line) > CAP:
        raise SystemExit(f"line breaks the cap: {len(line)} chars > {CAP}")
    if "\n" in line:
        raise SystemExit("the entry must be a single line")
    if "DROP DATABASE" not in line:
        raise SystemExit("the excuse has to admit what actually happened")


def main():
    line = build_line()
    check_cap(line)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
