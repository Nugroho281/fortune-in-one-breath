"""Fortune in One Breath — writes one fortune-cookie sentence to entry.txt.

Pure stdlib, Python 3.13, deterministic, no network, no arguments.
Output directory defaults to /output and can be overridden with the
MAKEFUN_OUTPUT_DIR environment variable (used for local testing).
"""

import os

FORTUNE = "At 1% battery the screen goes dark and the evening finally opens up."


def validate(fortune: str) -> None:
    """Check the fortune against the bounty gate before writing it.

    Raises ValueError with a clear message if any check fails:
    - length must be 1-80 characters;
    - exactly one sentence: a single terminal period, with no other
      sentence-ending punctuation ('.', '!', '?') inside;
    - no leading or trailing whitespace;
    - must be encodable as UTF-8;
    - must be plain ASCII with no control characters, so one character
      is exactly one byte (the bounty tie-break counts bytes).
    """
    if not 1 <= len(fortune) <= 80:
        raise ValueError(
            f"fortune must be 1-80 chars, got {len(fortune)}"
        )
    if fortune != fortune.strip():
        raise ValueError("fortune must not have leading/trailing whitespace")
    if not fortune.endswith("."):
        raise ValueError("fortune must end with a single terminal period")
    if any(c in fortune[:-1] for c in ".!?"):
        raise ValueError(
            "fortune must be exactly one sentence (no other '.', '!' or '?' inside)"
        )
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in fortune):
        raise ValueError("fortune must not contain control characters")
    if not fortune.isascii():
        raise ValueError("fortune must be plain ASCII (1 char = 1 byte)")
    try:
        fortune.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("fortune must be encodable as UTF-8") from exc


def main() -> None:
    validate(FORTUNE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
