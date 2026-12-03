"""Write the final boss name to the entry file."""

from pathlib import Path

BOSS_NAME = "Skarath Orphanmaker"
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(BOSS_NAME.encode("utf-8"))


if __name__ == "__main__":
    write_entry()
