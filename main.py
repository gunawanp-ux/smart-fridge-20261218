"""The smart fridge's group-chat line after the fourth 2 AM door opening."""

import os

ENTRY = (
    "Family update: fourth 2 AM opening tonight, and the leftover cake "
    "asked me to confirm it has not moved, multiplied, or secretly "
    "become a different snack since 1:47."
)
MAX_CHARS = 180


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
