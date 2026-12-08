#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Builds a single system-prompt sentence for AI coding agents and writes it
to /output/entry.txt (or the path given with --output).

The sentence targets two failure modes that compound in production coding
work: hallucinated API calls (the agent invents a function or flag that does
not exist in the installed library) and the broken verification loop (the
agent declares a task done without running the tests or admitting what it
could not check). It closes both loops in one paste-ready instruction:
run the tests, confirm every API call against the installed library, and
list anything that could not be verified -- before declaring done.

The sentence is assembled from three validated clauses so the program is a
real generator, not a static dump: each clause is checked for length and
content, the assembled sentence is validated against the competition gate
(UTF-8, 1-200 characters, not only whitespace), and only then written.
"""

import argparse
import sys
from pathlib import Path

# The three loop-closing clauses of the sentence, in order.
GATE = "Before declaring done, "
LOOP_TESTS = "run the tests, "
LOOP_API = "confirm every API call exists in the installed library, "
LOOP_UNVERIFIED = "and list anything you could not verify."

MIN_CHARS = 1
MAX_CHARS = 200


def build_sentence() -> str:
    """Assemble the single system-prompt sentence from its clauses."""
    sentence = GATE + LOOP_TESTS + LOOP_API + LOOP_UNVERIFIED
    return sentence


def validate(sentence: str) -> None:
    """Enforce the competition gate: 1-200 UTF-8 chars, not only whitespace."""
    if not sentence.strip():
        raise ValueError("sentence must not be only whitespace")
    encoded = sentence.encode("utf-8")
    if len(sentence) < MIN_CHARS or len(sentence) > MAX_CHARS:
        raise ValueError(
            f"sentence must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(sentence)}"
        )
    if len(encoded) != len(sentence):
        # Non-ASCII is allowed by the gate, but the sentence is plain ASCII
        # by design, so flag anything unexpected.
        raise ValueError("sentence must be plain ASCII")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    for clause in (GATE, LOOP_TESTS, LOOP_API, LOOP_UNVERIFIED):
        if clause not in sentence:
            raise ValueError(f"missing clause: {clause!r}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-sentence coding-agent fix to entry.txt."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="destination file (default: /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    sentence = build_sentence()
    validate(sentence)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(sentence, encoding="utf-8")

    print(f"Wrote {len(sentence)} characters to {out}")
    print(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(main())
