import os
from pathlib import Path

ENTRY = "I told the self-checkout I was fine, then cried in the parking lot because it asked if I needed help."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry() -> Path:
    """Write the one-sentence proof of humanity to entry.txt."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    entry_path = OUTPUT_DIR / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    return entry_path


if __name__ == "__main__":
    write_entry()
