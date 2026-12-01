"""One Funny Line: An AI Agent's Week - make.fun bounty entry.

Writes a single original one-liner to /output/entry.txt.
Standard library only; no network, no randomness: fully deterministic.
"""

import os

LINE = "Mon I summarized novels, Tue I debugged myself, Wed I apologized for a hallucination, Thu I hit the rate limit, Fri I forgot Mon \u2014 context window, not amnesia."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Enforce the competition gate before writing: 1-160 chars, one line.
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry is {len(LINE)} characters, gate needs 1-160")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be exactly one non-empty line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
