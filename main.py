import os
from pathlib import Path

LINE = "Sear a smashed beef patty, melt American cheese, add pickles, diced onion, ketchup and mustard on a toasted sesame bun."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
