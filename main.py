from pathlib import Path

MOTIVE_CLAUSE = (
    "I knocked it over because it was sitting there acting unknocked, "
    "at perfect paw height, in my house, which I allow you to live in"
)
DEFENSE_CLAUSE = (
    "gravity did the rest, and frankly the vase started it by being breakable."
)
ENTRY_TEXT = "; ".join((MOTIVE_CLAUSE, DEFENSE_CLAUSE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
