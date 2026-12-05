"""One-Sentence Office Joke-Off entry.

Writes a single original office-life joke to /output/entry.txt.
The joke is a plain-text one-liner: exactly one sentence, under 200
characters, with a setup that pays off in a surprising turn.
"""

import os

JOKE = (
    "I asked for a raise and my boss handed me more responsibility, "
    "which is technically a promotion the way a flood is technically a bath."
)


def main() -> None:
    # Gate self-check: exactly one sentence, 1-199 chars, valid UTF-8.
    assert 1 <= len(JOKE) <= 199, f"joke is {len(JOKE)} chars"
    assert JOKE.count(".") == 1 and JOKE.strip() == JOKE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
