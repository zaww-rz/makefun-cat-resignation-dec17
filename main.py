"""Write the one-line cat resignation entry (final)."""

from pathlib import Path

ENTRY = (
    "Effective immediately, I resign: my complimentary 6:00 a.m. yowling "
    "has been classified as a disturbance 214 times, not a service."
)


def render() -> str:
    """Return the entry exactly as it should be written, with one newline."""
    return ENTRY + "\n"


def main() -> None:
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(), encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
