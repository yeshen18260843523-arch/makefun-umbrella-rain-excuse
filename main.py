"""Confession of an umbrella that chose comfort over duty.

Written as a first-person statement from the umbrella itself: it saw
the gust, weighed the puddle against the meeting, and folded with
absolutely no shame about its design limits.
"""

import os
import sys
from pathlib import Path

SURRENDER = "I folded at the first gust"
MOTIVE = "your nine o'clock meeting looked scarier than the puddle"
VERDICT = "honestly I was built for drizzle, not heroics"
CEILING = 200


def confess() -> str:
    return f"{SURRENDER} because {MOTIVE}, and {VERDICT}."


def cross_examine(statement: str) -> None:
    if len(statement) > CEILING:
        raise ValueError(f"confession is {len(statement)} chars, ceiling {CEILING}")
    if "\n" in statement or "\r" in statement:
        raise ValueError("the umbrella gets one line, not a memoir")
    if not statement.startswith("I "):
        raise ValueError("the umbrella must speak for itself, in first person")
    for detail in ("gust", "puddle", "meeting", "drizzle"):
        if detail not in statement:
            raise ValueError(f"the excuse is missing its {detail}")
    if statement.count(".") != 1 or not statement.endswith("."):
        raise ValueError("exactly one sentence means exactly one full stop")


def where_to(arguments: list[str]) -> Path:
    if len(arguments) > 1:
        return Path(arguments[1])
    return Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main(arguments: list[str]) -> int:
    statement = confess()
    cross_examine(statement)
    target = where_to(arguments)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(statement, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
