"""Write the honest restart popup line to entry.txt (no trailing newline)."""

import os

LINE = (
    "Update installed, restart required. Yes, we know about the 40 tabs. "
    "No, we won't save them. Yes, the progress bar will lie at 99% for 27 minutes."
)


def main():
    assert 1 <= len(LINE) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
