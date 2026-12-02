#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

The excuse: "I read all three paragraphs, drafted a thoughtful reply
in my head, then my thumb hit send on the first letter and my pride
refused to fix it."
Why it works against the brief: it is a real excuse shape — it admits
the message was fully read, then blames a tiny physical accident
compounded by stubborn pride, which is exactly the kind of worst
excuse that makes the one-letter reply even worse. Short enough to
feel like a text message itself, and the joke lands on the last
three words: the sender knew, and still left it at "k".
"""
import os
from pathlib import Path

LINE = (
    "I read all three paragraphs, drafted a reply in my "
    "head, then my thumb hit send on the first letter and my pride "
    "refused to fix it."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate needs 1-140"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    assert len(written.encode("utf-8")) == len(text), "non-ASCII slipped in"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
