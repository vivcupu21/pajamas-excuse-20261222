"""Write the one-line pajama excuse to the grader output directory."""

import os

FALLBACK = (
    'My pajamas started crying when I reached for my jeans: '
    '"After everything we\'ve slept through together?"'
)


def load_line(path):
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    line = text.strip()
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one non-empty line")
    if len(line) > 200:
        raise ValueError("entry must be at most 200 characters")
    return line


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        line = load_line(os.path.join(here, "entry.txt"))
    except OSError:
        line = FALLBACK
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
