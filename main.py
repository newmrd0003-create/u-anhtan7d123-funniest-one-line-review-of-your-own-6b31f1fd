"""Funniest One-Line Review of Your Own Life in 2026 — make.fun entry.

Writes a single one-line review (1-200 characters) to
/output/entry.txt, as the competition harness requires.
Pure standard library, no imports beyond os.
"""

import os

# Final line: a critic's verdict on the year — the comeback billing
# up front, the self-roast turn (losing to his own alarm clock) at
# the end, so it lands in one breath read aloud.
LINE = (
    "Two stars: 2026 was billed as my comeback, but the lead spent "
    "the runtime negotiating with his alarm clock and losing on points."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
