"""Write one tiny invented holiday (<=140 chars) to entry.txt."""

import os

HOLIDAY = (
    "Tiny Trophy Day: Crown a spoon atop a mug for today's smallest win"
    "—the found sock, the caught bus—and applaud for 10 full seconds."
)


def main():
    assert 1 <= len(HOLIDAY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HOLIDAY)


if __name__ == "__main__":
    main()
