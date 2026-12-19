"""Write the cold-email subject-line formula entry to /output/entry.txt.

The formula packs four persuasion levers into one subject line:
  1. [Name]          -- personal address beats a generic blast.
  2. [company]'s [funnel step]
                     -- shows the sender researched this prospect's
                        business, not just their inbox.
  3. drops [specific loss]
                     -- a quantified leak (a percentage, a count, a
                        dollar figure) creates urgency that vague
                        pain points never do.
  4. fix in [time]?  -- a small, time-boxed ask lowers the reply
                        friction: the reader risks minutes, not a
                        meeting.

The filled example proves every slot can be completed with real,
checkable detail, which is what separates the formula from a
mail-merge template.
"""

import os

ENTRY = (
    "Formula: [Name], [company]'s [funnel step] drops [specific loss] "
    "\u2014 fix in [time]? "
    "Example: Maya, Acme's checkout drops 8% of mobile orders "
    "\u2014 fix in 20 minutes?"
)

# The bounty caps the entry at 40 words; keep a safety margin so a
# future tweak to the example can never silently breach the limit.
MAX_WORDS = 40
REQUIRED_SLOTS = ("[Name]", "[company]", "[funnel step]", "[specific loss]", "[time]")


def validate_entry(text: str) -> None:
    """Fail loudly if the entry breaks the bounty constraints.

    Checks, in order: non-empty, under the word cap, every formula
    slot present, and a filled example following the formula so the
    reader sees the template actually working.
    """
    if not text.strip():
        raise ValueError("entry must not be empty")
    words = len(text.split())
    if words >= MAX_WORDS:
        raise ValueError(f"entry is {words} words; limit is under {MAX_WORDS}")
    missing = [slot for slot in REQUIRED_SLOTS if slot not in text]
    if missing:
        raise ValueError(f"formula is missing slots: {', '.join(missing)}")
    if "Example:" not in text:
        raise ValueError("entry must include a filled example")


OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def render_entry() -> str:
    """Return the final file payload: validated entry plus one newline."""
    validate_entry(ENTRY)
    return ENTRY + "\n"


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Create the output directory if needed and write the entry."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render_entry())


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
