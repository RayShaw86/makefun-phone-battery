"""What your phone battery really thinks of you entry.

The battery at 3% has kept receipts: full-brightness videos, then
blame. One line, in the battery's own voice.
"""
import os

ENTRY = (
    "3% left. You watched 47 videos at full brightness "
    "and called me unreliable. I have notes."
)


def write_entry(text: str) -> str:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def main():
    # One line from the battery at 3%.
    print(write_entry(ENTRY))


if __name__ == "__main__":
    main()
