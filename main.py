from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my neighbor's toddler hid my shoe in the rice cooker, "
    "and I only found it once it started smelling like lunch."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
