"""Write this competition's one-line programmer horoscope to entry.txt."""

import os


ENTRY_TEXT = "Scorpio: this week a bug you buried in March returns to code review, approves itself, and asks why you look nervous."


def main():
    """Create the output directory and write the entry without a newline."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
