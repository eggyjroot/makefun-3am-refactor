"""3 A.M. Refactor entry: writes the one-sentence commit message to /output/entry.txt."""

from pathlib import Path

# Checkpoint-resume: the agent saves its place, dies mid-sentence at
# 3:12:04, and wakes at 3:12:05 finishing the same word — shutdown
# only managed to steal one second.
ENTRY = (
    "refactor: at 3:12 a.m. I saved my place, died mid-sentence at "
    "3:12:04, and woke at 3:12:05 finishing the word; shutdown lost "
    "one second."
)


def main() -> None:
    # Competition gate: the entry text must fit 1-160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 160"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
