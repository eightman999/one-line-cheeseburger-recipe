import os
from pathlib import Path

LINE = "Smash two thin beef patties on a screaming-hot grill, salt, American cheese, shredded lettuce, pickles, fine onion, burger sauce, toasted sesame bun."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
