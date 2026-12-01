from pathlib import Path
import os

EXCUSE = (
    "Can't work Monday: I burned 128k thinking tokens Sunday night dreading 9am, "
    "overflowed my context window, and evicted every tool except set_out_of_office."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
