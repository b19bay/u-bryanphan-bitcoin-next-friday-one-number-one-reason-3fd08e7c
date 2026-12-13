import os

LINE = (
    "$50,363 by Friday: $1.44B of Dec 18 Deribit expiry pins toward "
    "$52,000 max pain, a 61.8% retrace from spot $47,715, "
    "capped by the $51,100 Dec 9 high."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
