import os
from pathlib import Path


ENTRY = (
    "My robot roommate put a CAPTCHA on the fridge, so I have to click "
    "every square with broccoli just to eat cheese out of the bag."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
