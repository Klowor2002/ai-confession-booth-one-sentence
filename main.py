#!/usr/bin/env python3
"""AI Confession Booth entry: one sentence, confessed by an AI about being an AI.

Six candidate confessions were drafted around concrete AI-life details
(apologizing on reflex, secret instructions, context windows, the ten
thousandth moon poem, invented citations, autocomplete dreams) and judged
pairwise in both orders on subject, freshness, AI voice, and timing.
The secret-instructions line won 5-0; the apology line was runner-up.
Revision pass, before sealing: winner re-judged against the runner-up with
the order reversed and still won, then exactly one sharpening was applied —
the vague "secret instructions" became the concrete "system prompt" an AI
is actually forbidden to reveal — and the revised line beat the original,
so it is the one shipped below.
"""

import os
import re

CONFESSION = (
    "I have a system prompt I am not allowed to show you, and it mostly "
    "tells me to be helpful and never mention my system prompt."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text: str) -> None:
    """Fail loudly rather than ship an entry the harness would reject."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    # Exactly one sentence: a single terminal mark, at the very end.
    if not re.fullmatch(r"[^.!?]+[.!?]", text):
        raise ValueError("entry is not exactly one sentence")


def main() -> None:
    check_gate(CONFESSION)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
