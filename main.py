"""Write one reply designed to end a heated group chat cold."""

import os
from pathlib import Path

# A mock-official ruling with escalating penalties for appealing:
# silence becomes the cheapest move anyone in the thread can make.
REPLY = (
    "Official ruling: everybody wins, and the prize is hosting. "
    "Anyone who appeals hosts twice, does dishes, and explains "
    "this thread to Mom."
)


def check_reply(text: str) -> None:
    words = text.split()
    assert 1 <= len(words) <= 25, f"reply must be 1-25 words, got {len(words)}"
    assert 1 <= len(text) <= 280, f"reply must be 1-280 chars, got {len(text)}"
    assert text.strip(), "reply must not be only whitespace"


def main() -> None:
    check_reply(REPLY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(REPLY + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == REPLY + "\n", "entry.txt did not round-trip"
    print(written, end="")


if __name__ == "__main__":
    main()
