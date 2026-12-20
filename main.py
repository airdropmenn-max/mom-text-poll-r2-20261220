"""Mom Just Learned to Text: write the one-line entry."""

import os

TEXT = "Made a poll, kids: Sunday roast at mine, 6pm, tap YES. Dad voted 4 times. He's still not carving. -Mom"


def main() -> None:
    assert 1 <= len(TEXT) <= 120, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
