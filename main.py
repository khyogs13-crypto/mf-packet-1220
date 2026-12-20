"""One Packet, One Genius Upgrade entry.

Writes exactly one English sentence (at most 180 characters) naming the
single best upgrade for a packet of instant noodles: an egg yolk whisked
off the heat with the seasoning packet and hot noodle water, so the sauce
turns glossy and silky instead of scrambling.
"""

import os
from pathlib import Path

# Trimmed after a first run measured 183 characters: "savoury and" was cut
# so the sentence lands safely inside the 180-character gate.
ENTRY = (
    "Off the heat, whisk one egg yolk with the seasoning packet and hot "
    "noodle water, then toss until every strand turns glossy, golden and "
    "silky, rich as a five-minute carbonara."
)

MAX_CHARACTERS = 180
# The grader reads /output/entry.txt; ENTRY_OUTPUT only redirects local tests
# so a test run never overwrites another entry's output on a shared machine.
OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def validate_entry(text: str) -> None:
    """Enforce the gate: 1-180 characters, one sentence, not blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(text)} characters, over {MAX_CHARACTERS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a full stop")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
