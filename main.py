"""Custody Negotiation — entry for One Line: The Funniest Reason You Are Running Late Today."""

import os

TEXT = (
    "I spent twenty minutes negotiating key custody with a crow "
    "who refused to settle for anything less than almond butter."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
