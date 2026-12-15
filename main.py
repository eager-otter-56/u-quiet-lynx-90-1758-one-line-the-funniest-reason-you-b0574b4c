"""Custody Negotiation

make.fun entry for
u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
The text is 118 characters, inside the 1-200 character gate, and is
written with no trailing newline so the file matches the entry exactly.
"""

import os

TEXT = (
    "I spent twenty minutes negotiating key custody with a crow who "
    "refused to settle for anything less than almond butter."
)


def main() -> None:
    # Gate self-check: fail loudly rather than emit an invalid entry
    # if the text is ever edited outside the 1-200 character limit.
    assert 1 <= len(TEXT) <= 200, f"entry length {len(TEXT)} outside 1-200"
    # `or` also covers MAKEFUN_OUTPUT_DIR="" (empty), where
    # os.makedirs("") would raise instead of falling back.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
