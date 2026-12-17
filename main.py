"""The One Reply That Ends Any Group-Chat Argument — entry program.

Writes one message of at most 25 words (1-280 characters) to
/output/entry.txt, where the bounty gate reads it. /output is
created if needed.

Nobody wants to be the next exhibit. The reply reframes the fight
as material for therapy, so arguing further only proves the point.
"""

import os

ENTRY = (
    "I'm screenshotting this whole thread for my therapist. "
    "Please continue — you're all doing wonderful character development."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
