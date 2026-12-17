import os

LINE = (
    "Family update: he's opened me four times, eaten nothing, and just "
    "whispered 'we meet again' to the leftover rice like it owes him money."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
