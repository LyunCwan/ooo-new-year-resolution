"""The Funniest Out-of-Office Reply for New Year's Day: one line.

Push v3: v1 direct-address punch placed 148/918, v2 delegated-to-January-me fell to 677/1,103. Back to direct address, tighter: resolution to say no, reader's email is the first rep.
"""

import os

TEXT = "I'm out of office until January 2nd — my resolution is to say no more often, so consider this email my first rep."
# gate: one line, verified locally 113/200 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
