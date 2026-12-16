import os

TEXT = (
    "Investigating, 3:09 a.m.: our API answers every request with silence. "
    "Either it's an outage, or it finally learned boundaries."
)


def main():
    assert 1 <= len(TEXT) <= 140
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
