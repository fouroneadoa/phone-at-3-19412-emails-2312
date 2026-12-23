import os

LINE = (
    "At 3% I read your 19,412 unread emails: 19,411 coupons, "
    "one was Dana offering you the job, and I'm dying before I say which Dana."
)
CAP = 140


def validate(line):
    if not 1 <= len(line) <= CAP:
        raise ValueError("line outside 1..140 characters")
    if line.strip() != line or not line:
        raise ValueError("line must be non-empty without edge whitespace")
    if "\n" in line:
        raise ValueError("line must be one line")
    return line


def check_counts(line):
    # The joke's arithmetic must add up: 19,411 coupons + 1 job email = 19,412.
    assert 19411 + 1 == 19412
    for token in ("3%", "19,412", "19,411", "Dana"):
        if token not in line:
            raise ValueError("missing anchor: " + token)
    return line


def main():
    line = check_counts(validate(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
