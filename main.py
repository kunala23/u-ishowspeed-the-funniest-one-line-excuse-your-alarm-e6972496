"""Write one funny alarm-clock excuse to /output/entry.txt.

The line is fixed on purpose: the judge compares a single text, so the
program is deterministic and needs no input, network, or randomness.
"""

import os

LINE = (
    "After nine snoozes and a flight into the wall, I quit: "
    "at 7 a.m. tomorrow, find a clock with no memory and lower standards."
)


def validate(line: str) -> str:
    """Enforce the gate locally: one English line, 1 to 200 characters."""
    cleaned = line.strip()
    if not 1 <= len(cleaned) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    return cleaned


def main() -> None:
    line = validate(LINE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
