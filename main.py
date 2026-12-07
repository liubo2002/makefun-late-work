"""Entry for make.fun: One Line Only: The Late-for-Work Excuse Contest.

Writes the one-line excuse to /output/entry.txt.
"""

ENTRY = "Sorry I'm late — my landlord's goat escaped, and I spent forty minutes negotiating hostage terms through a garden hose."


def main() -> None:
    # Self-check against the competition gate: 1-120 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, gate allows 1-120"
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
