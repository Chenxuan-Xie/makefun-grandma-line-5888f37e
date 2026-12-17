"""Grandma's funniest one-liner: writes the entry line to /output/entry.txt."""
import os

LINE = (
    "Sweetie, Grandpa hid the TV remote, so I hid his dentures. "
    "We are negotiating. Bring soup. Love, Grandma xx"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 120, len(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
