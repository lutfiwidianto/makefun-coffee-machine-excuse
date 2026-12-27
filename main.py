"""Write the coffee machine's one-line Monday excuse to /output/entry.txt."""

import os

LINE = (
    "I'm drip-feeding Monday's espresso until you empty my grounds bin, "
    "unseen since Thursday. It misses you. I don't."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE or LINE != LINE.strip():
        raise ValueError("entry must be one non-blank line with no padding")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
