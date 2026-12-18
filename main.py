"""One forgotten meeting, one bed with a surprisingly strong legal team."""

from pathlib import Path

EXCUSE = (
    "Sorry, my bed filed a formal objection to me leaving, "
    "and honestly, it presented the stronger case."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
