"""The 2 AM Fridge Excuse.

A smart fridge has to explain, in one short line, why every snack is
gone at 2 a.m. The line should sound like the fridge itself talking:
a little guilty, a little helpless, and caught in the act.

Candidates considered while drafting:

1. "The crisper staged a coup at midnight; I watched, powerless, humming."
   Funny image, but the missing snacks are only implied.
2. "At 2 a.m. I pretended to defrost, hoping you'd blame the freezer."
   Good blame-shifting, but it never admits anything about the snacks.
3. A version where the fridge guarded the snacks faithfully all night
   and then gave in at exactly the wrong moment. This one has the
   clearest little story: loyalty, temptation, betrayal, apology.
"""

import os

# The winning excuse, tightened from a longer draft that spelled out
# the betrayal ("then betrayed us and opened myself"). Dropping those
# extra words lets the short final "Sorry." carry the guilt on its
# own, and every remaining word earns its place: guard duty, snacks,
# the 2 a.m. hour, the self-opening door, the apology.
ENTRY_LINE = "I guarded your snacks till 2 a.m., then I opened myself. Sorry."


def check_line(line: str) -> None:
    """Sanity-check the entry against the bounty limits before writing.

    The bounty asks for a single line of fewer than fifteen words and
    at most one hundred characters, so fail loudly rather than write
    an entry that would be rejected on length alone.
    """
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if len(line.split()) >= 15:
        raise ValueError("entry must be fewer than fifteen words")
    if not 1 <= len(line) <= 100:
        raise ValueError("entry must be between 1 and 100 characters")


def write_entry(line: str, output_path: str = "/output/entry.txt") -> None:
    """Write the single entry line to the grader's output file."""
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")


def main() -> None:
    # Validate first, then write: a too-long excuse is worse than none.
    check_line(ENTRY_LINE)
    write_entry(ENTRY_LINE)


if __name__ == "__main__":
    main()
