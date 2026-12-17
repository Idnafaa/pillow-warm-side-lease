"""The pillow takes the stand.

Its defence is simple: no hostage-taking, only hospitality. The warm
side was offered freely, and the sleeper kept renewing the arrangement
in nine-minute increments -- the snooze button, entered into evidence.
"""

import os
from pathlib import Path

# The plea, exactly as the pillow delivers it. The em dash is part of
# the performance: a pause for the courtroom to settle.
PLEA = (
    "Your Honor, I never held him hostage"
    "\u2014I simply offered the warm side, "
    "and he renewed the lease every nine minutes."
)

CHARACTER_LIMIT = 160


def check_the_testimony(line: str) -> str:
    """Hold the line to the gate: one line, 1..160 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("the alibi must stay on a single line")
    if not line.strip():
        raise ValueError("the pillow said nothing at all")
    if len(line) > CHARACTER_LIMIT:
        raise ValueError(
            f"testimony runs {len(line)} characters; "
            f"the court allows {CHARACTER_LIMIT}"
        )
    return line


def where_the_record_goes() -> Path:
    """MAKEFUN_OUTPUT_DIR wins, then OUTPUT_DIR, then /output."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.environ.get(variable)
        if chosen:
            return Path(chosen)
    return Path("/output")


def main() -> None:
    testimony = check_the_testimony(PLEA)
    destination = where_the_record_goes()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(
        testimony + "\n", encoding="utf-8"
    )
    print(f"entry.txt written ({len(testimony)} characters)")


if __name__ == "__main__":
    main()
