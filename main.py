"""Self-Incriminating Bug Lines: The Long Comedy Jam entry.

Writes one bug-report subject line to /output/entry.txt.
Pure standard library, no dependencies.
"""

import os

LINE = (
    "Secret group chat invited my boss after I typed his name "
    "to warn everyone he was coming"
)


def validate(line: str) -> str:
    if line != line.strip():
        raise ValueError("entry must not carry leading/trailing space")
    if not line.isascii():
        raise ValueError("entry must stay plain ASCII for byte-exact output")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    # Premise guard: the secret chat, the boss it invited, and the
    # warning that caused it must all survive any future edit, so the
    # reporter's blunder stays unmistakable from the line alone.
    for part in ("Secret group chat", "invited my boss", "typed his name",
                 "warn everyone he was coming"):
        if part not in line:
            raise ValueError(f"entry lost a required beat: {part!r}")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
