from pathlib import Path

# Blaming the printer's conscience beats blaming the paper tray.

ENTRY = "The printer didn't jam — it read my document, judged my life choices, and went on strike in solidarity with my deadline."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
