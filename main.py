"""Fortune in One Breath — writes one fortune-cookie sentence to entry.txt.

Pure stdlib, Python 3.13, deterministic, no network, no arguments.
Output directory defaults to /output and can be overridden with the
MAKEFUN_OUTPUT_DIR environment variable (used for local testing).
"""

import os

FORTUNE = "Spend your attention like the last coin in your pocket."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
