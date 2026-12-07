"""One line roast entry: the test suite that always fails on Friday.

The roast works by stacking three absurdities in a single sentence. First
the whole suite is one test, so there is no coverage to hide behind. Then
that single test asserts True, the weakest possible claim, so it cannot
fail on logic. Finally it still fails every Friday at 5pm, which pins the
blame on flaky timing, environment drift, or a deploy nobody owns. The
joke lands because each clause removes the next excuse a developer would
reach for.

Mechanism of the roast, clause by clause:

* "a single test named test_it_works" sets up a suite with no breadth at
  all. One test cannot cover a codebase, so the name itself confesses the
  gap while pretending everything is fine.
* "it asserts True" removes the last possible excuse for a meaningful
  failure. An assertion that cannot be wrong means the test checks
  nothing, so a red run cannot be blamed on a real regression.
* "it still fails every Friday at 5pm" delivers the punchline. The only
  thing left to blame is the environment: the Friday deploy, the clock,
  the flaky runner, the machine nobody maintains. The suite fails on a
  schedule, which is the most damning kind of failure because it proves
  nobody investigated it, they just learned to live with it.

The entry is deliberately plain spoken. No jargon, no setup, no second
sentence to dilute it. The reader pictures their own Friday 5pm failure
before the sentence ends, which is what makes a one liner sting.
"""

from pathlib import Path

ENTRY = "Your entire test suite is a single test named test_it_works, it asserts True, and it still fails every Friday at 5pm."

OUTPUT_PATH = Path("/output/entry.txt")


def validate_line(line: str) -> str:
    """Return the line unchanged once it passes the competition gate."""
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = validate_line(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
