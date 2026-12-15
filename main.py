"""The duck funeral procession: stdlib only, deterministic."""
import os

LINE = "I got stuck behind a duck funeral procession crossing the road \u2014 twenty ducks, one tiny coffin, and legally I couldn't overtake."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
