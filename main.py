"""Write the one-line late excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late, I got stuck behind a man carrying a full-length "
    "mirror down the stairs and spent ten minutes walking behind myself."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
