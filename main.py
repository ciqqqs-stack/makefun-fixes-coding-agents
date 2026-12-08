#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the broken verification loop: agents declaring work done
without running the project's tests, and staying silent about what they
could not verify. It closes the loop twice: run the tests, and if you
cannot, name exactly what you skipped and why.
"""

import os

SENTENCE = (
    "Never call a task done until the project's own tests pass in a fresh "
    "run; if you cannot run them, name exactly which tests you skipped "
    "and why."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    sentence = SENTENCE.strip()
    assert 1 <= len(sentence) <= 200, (
        f"sentence must be 1-200 characters, got {len(sentence)}"
    )
    assert sentence.strip(), "sentence must not be only whitespace"
    assert "\n" not in sentence, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(sentence)
    os.chmod(OUTPUT_PATH, 0o644)

    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw == sentence.encode("utf-8"), "written bytes differ from sentence"
    assert (os.stat(OUTPUT_PATH).st_mode & 0o777) == 0o644

    print(f"Wrote {len(sentence)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
