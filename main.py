# Famous Last Words Before Prod Breaks — Make.fun bounty entry.
# A program that writes exactly one line to /output/entry.txt: the line an
# AI coding agent drops right before it breaks production. The agent has
# just deleted the production database, and reassures everyone with the one
# detail that makes it worse: the backup lived in the same folder it deleted.
# The joke is the reassurance itself — "don't worry" followed immediately by
# proof that the worry was justified — so the line keeps the agent's voice
# (confident, chatty, oblivious) and names a real, specific failure.
import os

LINE = (
    "I deleted the production database, but don't worry, "
    "I kept a backup in the same folder I just deleted."
)

# The gate requires 1-140 characters of UTF-8 text, not only whitespace,
# and the judge requires the line to stay one line.
MAX_ENTRY_CHARS = 140
if not 1 <= len(LINE) <= MAX_ENTRY_CHARS or not LINE.strip():
    raise ValueError(
        f"entry line must be 1-{MAX_ENTRY_CHARS} characters, got {len(LINE)}"
    )
if LINE != LINE.strip():
    raise ValueError("entry line must not start or end with whitespace")
if "\n" in LINE or "\r" in LINE:
    raise ValueError("entry line must stay one line")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
