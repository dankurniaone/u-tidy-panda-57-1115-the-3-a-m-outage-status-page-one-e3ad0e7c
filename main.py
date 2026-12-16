import os

ENTRY = (
    "3:03 a.m.: a deploy called 'quick-fix-final-v2' took the site down "
    "at 2:58. Rollback finished 3:19; the optimist has been located."
)


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY and "  " not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
