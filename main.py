"""Guard: excuse is one non-blank line within 120 characters.

Last Cookie Excuse: a one-line comedy entry for make.fun.

The scene is built from three refusals and one act of reluctant
heroism. Santa has passed, the reindeer have passed, and the milk
is losing its nerve, so the narrator steps in and ends the tense
little standoff in the only way available at a Christmas table.
"""

import os
from pathlib import Path


def build_excuse() -> str:
    """Assemble the excuse from its beats, keeping the punch last."""
    refusals = [
        "Santa left it",
        "the reindeer declined it",
        "the milk was getting nervous",
    ]
    opening = ", ".join(refusals[:2])
    tension = f"and {refusals[2]}"
    resolution = "so I ate it to end the standoff."
    return f"{opening}, {tension}, {resolution}"


def check_line(line: str) -> None:
    """Fail loudly if the line would break the competition gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 120:
        raise ValueError(f"entry is {len(line)} characters; limit is 120")
    line.encode("utf-8")  # the gate requires UTF-8 text


def output_directory() -> Path:
    """Use /output in the grader, with an override for local tests."""
    override = os.environ.get("OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def main() -> None:
    line = build_excuse()
    check_line(line)

    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    # Write in place rather than clearing the folder: in the grader
    # /output is a mount point, and removing it would fail.
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
