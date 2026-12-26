"""Resolution-broke entry: one funny line, written to /output/entry.txt.

The joke is a confession with a receipt attached: the resolution was
saving money, and the evidence against it itemises itself.
"""

import os

# Kept under the 160-character gate with room to spare; the date does
# the timing work, the shopping list does the damage.
LINE = (
    "I resolved to save money in January; by January 2 I had bought a gym "
    "membership, three planners, and a 'budget' espresso machine."
)


def main() -> None:
    """Write the line where the harness reads it, and echo it once."""
    # Fail loudly at home rather than silently at the gate.
    assert len(LINE) <= 160, f"line runs to {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
