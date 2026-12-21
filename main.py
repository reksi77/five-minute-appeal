"""Write one snooze excuse to /output/entry.txt.

The line is a sleepy person's receipt-backed appeal: the alarm rang at
6:00 for a 9:00 meeting, so it is either three hours early or it owes
sleep, and five minutes settles the debt.
"""

from pathlib import Path

LINE = (
    "You beeped at 6:00 for a 9:00 meeting, so you're either three "
    "hours early or you owe me sleep, and I'll settle for five minutes."
)


def check(line: str) -> bytes:
    """Enforce the bounty gate locally: one sentence, 1-200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be a single sentence ending in a period")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be one trimmed line of text")
    return (line + "\n").encode("utf-8")


def main() -> None:
    payload = check(LINE)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_bytes(payload)


if __name__ == "__main__":
    main()
