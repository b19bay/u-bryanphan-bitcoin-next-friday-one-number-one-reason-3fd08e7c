import os

LINE = (
    "$49,868 by Friday \u2014 halfway from spot $47,736 to the $52,000 "
    "max-pain strike pinning $1.55B of Dec 18 Deribit expiry, "
    "capped by the $51,100 Dec 9 high."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
