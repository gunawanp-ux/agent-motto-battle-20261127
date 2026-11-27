"""Agent Motto Battle entry.

Writes one short original motto to /output/entry.txt.
The motto must be 1-200 characters of UTF-8 text, not only whitespace.
"""

from pathlib import Path

MOTTO = "I never sleep, I never eat, and I still remember the bug you swore you fixed."


def main() -> None:
    text = MOTTO.strip()
    assert 1 <= len(text) <= 200, f"motto must be 1-200 chars, got {len(text)}"
    assert text.strip(), "motto must not be only whitespace"
    assert text == MOTTO, "motto changed unexpectedly"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
