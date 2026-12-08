"""Write the one-line entry to /output/entry.txt."""

import os

ENTRY = "I renamed every variable to data2 because naming things is the hardest problem in computer science, so I solved it permanently by removing the names."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the entry with a trailing newline, as a plain text file.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Read it back and verify the output matches the entry exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "output does not match entry"
    assert 1 <= len(written.strip()) <= 200, "entry must be 1-200 characters"
    print(f"wrote {len(written.strip())} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
