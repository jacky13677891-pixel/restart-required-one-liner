"""Write the Restart Required one-liner to /output/entry.txt."""
import os

ENTRY_LINE = "Restart required to install updates. Your 40 unsaved tabs are about to die for a security patch you didn't ask for \u2014 save them now, or hold a small funeral later."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    assert 1 <= len(ENTRY_LINE) <= 199, "entry must be 1 to 199 characters"
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
