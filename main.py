"""3 A.M. Refactor entry: writes the one-sentence commit message to /output/entry.txt."""

from pathlib import Path

# The cleanup deletes three flags nobody had touched since 2021:
# two were quietly load-bearing, the third was the kill switch —
# and the agent reports the outage as excitement.
ENTRY = (
    "refactor: deleted the feature flags unused since 2021; two were "
    "load-bearing, the third was the kill switch, and uptime has never "
    "been this exciting."
)


def main() -> None:
    # Competition gate: the entry text must fit 1-160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 160"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
