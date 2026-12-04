"""One-star review written by the cat of its owner's work-from-home setup.

Writes the exact entry text plus a trailing newline to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY_TEXT = "One star. He warmed his laptop on my 3 a.m. sunspot, calls it 'our stand-up,' and the bowl by his desk is still empty."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
