"""Write one bathroom-mirror note to /output/entry.txt.

The note is fixed text: every run produces byte-identical output.
"""

import os

NOTE = (
    "Morning, love \u2014 if you're squinting at this, your glasses "
    "are by the sink, and you still look great blurry."
)


def check_note(note: str) -> None:
    """Guard the gate rules: one line, 1 to 140 characters, real text."""
    if not 1 <= len(note) <= 140:
        raise ValueError("note must be 1 to 140 characters")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if not note.strip():
        raise ValueError("note must not be only white space")


def main() -> None:
    check_note(NOTE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != NOTE + "\n":
        raise ValueError("written entry does not match the note")


if __name__ == "__main__":
    main()
