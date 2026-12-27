"""make.fun battery contest entry.

One original line, delivered by a battery that is dying at 12 percent.
"""

import os

MAX_CHARS = 140

# Final: the walkout becomes concrete, and "remaining charge" sets up the last word.
MESSAGE = (
    "I'm not dying, I'm on strike. Twelve percent is my final offer: "
    "one charger, or I walk out with the remaining charge. Your move, boss."
)


def main():
    length = len(MESSAGE)
    if length > MAX_CHARS:
        raise ValueError(f"MESSAGE is {length} characters; limit is {MAX_CHARS}")
    if "\n" in MESSAGE or "\r" in MESSAGE:
        raise ValueError("MESSAGE must stay on one line")

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(MESSAGE)


if __name__ == "__main__":
    main()
