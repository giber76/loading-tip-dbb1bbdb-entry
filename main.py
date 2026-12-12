"""Write one loading-screen tip for real life to /output/entry.txt."""

import os

LINE = (
    "Tip: Mark the email unread to save your progress "
    "at the exact moment you gave up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
