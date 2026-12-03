"""Entry for make.fun "The Alarm Clock's Funniest Excuse".

The alarm clock's own funniest excuse, written as an incident log
(playbook device 8 — odd format). Writes the line to /output/entry.txt.
"""

import os

LINE = "06:00 ALARM: rang. 06:09 USER: snoozed ×9. 06:47 ALARM: closed ticket as 'user declined'."


def main() -> None:
    # Enforce the bounty gate ourselves: 1-140 chars, one line, not blank.
    # (No explicit cap in the requirements file, so the 140-char fallback applies.)
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
