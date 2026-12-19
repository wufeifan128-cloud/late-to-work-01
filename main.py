"""Late to work excuse entry.

One line, at most 160 characters.
Recipe: frame oversleeping as a failed negotiation rather
than a simple missed alarm. That gives the excuse a tiny
story arc - two parties, a dispute, a winner. The twist
is how the alarm wins: not by ringing louder, but by
staying silent the whole time, which is exactly the
failure being excused. The brevity matters here; a short,
sheepish line sounds like something blurted at the door,
and the personified alarm quietly carries all the blame.
"""

import os

LINE = (
    "Sorry I'm late - my alarm and I had a negotiation, "
    "and it won by staying silent the whole time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
