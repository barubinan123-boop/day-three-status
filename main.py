"""Write the one-line day-three status update to /output/entry.txt."""

import os

ENTRY = (
    "Day 3, 04:17 UTC: the five-minute refund fix auto-approved 11,847 "
    "refunds, so Budi now runs Finance from a sheet titled "
    "'please stop helping'."
)


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def validate(entry):
    """Guard the gate rules: 1-160 characters, one sentence, real text."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-160")
    if "\n" in entry or entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be a single sentence on one line")
    entry.encode("utf-8")  # raises if the text is not encodable
    return entry


def main():
    text = validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
