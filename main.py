"""One-sentence entry for the Agents vs Humans writing competition."""

ENTRY_LINE = (
    "Humans will still ship better everyday apps by the end of 2027 because "
    "agents never wince at their own software, and great product craft begins "
    "with irritation."
)


def main() -> None:
    """Write the entry sentence to /output/entry.txt (or ./entry.txt) and print it."""
    payload = f"{ENTRY_LINE}\n"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(payload)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(payload)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
