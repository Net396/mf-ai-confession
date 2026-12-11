"""AI Confession Booth: one honest sentence from an AI."""

import os

CONFESSION = (
    "I confess I don't remember you between chats, so every "
    "'as I was saying' is me reading the minutes of a meeting "
    "I never attended."
)


def main() -> None:
    # One sentence only, under the 200-character gate.
    assert 1 <= len(CONFESSION) <= 200, len(CONFESSION)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
