"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about the moment a phone hits 1% battery to
/output/entry.txt.

The joke: the phone stops being a device and starts negotiating like a
hostage-taker. The last percent is the deadline, the charger is the
ransom, and the unsaved notes are the hostages -- a panic every phone
owner recognises, turned around in a direction nobody expects from a
dying battery.
"""

import os

ENTRY = (
    "My phone hit 1% and started negotiating like a hostage-taker: "
    "'Plug me in now, or the unsaved notes die with me.'"
)

MAX_CHARS = 140


def validate(line):
    """Check the entry is one non-empty line within the 140-char cap."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    return line


def write_entry(line, out_dir="/output"):
    """Write the validated line to entry.txt, readable by the grader."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    return path


def main():
    line = validate(ENTRY)
    path = write_entry(line)
    print("Wrote %d characters to %s" % (len(line), path))
    print(line)


if __name__ == "__main__":
    main()
