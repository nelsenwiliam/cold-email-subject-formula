"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [Name], [company]'s [funnel step] drops [specific loss] "
    "\u2014 fix in [time]? "
    "Example: Maya, Acme's checkout drops 8% of mobile orders "
    "\u2014 fix in 20 minutes?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
