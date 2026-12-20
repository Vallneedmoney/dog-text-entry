"""The Funniest Text Your Dog Would Send You — make.fun entry.

Writes one dog text message to /output/entry.txt (UTF-8, 1-160 chars).
"""

import os

LINE = (
    "I buried your car keys by the fence at 8am so you couldn't leave. "
    "I have since forgotten which fence. We walk now."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
