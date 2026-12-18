"""Explain the job to Grandma, rebuild mechanism.

Incumbent explained the cloud warehouse and landed
2050 of 4150: relatable, no victim, no cover-up.
This one confesses the actual job: delete the button
that caused the 3 a.m. calls, then blame the button
in writing. Transgression plus cover-up, one breath.
"""

import os

TEXT = (
    "Grandma, companies pay me to delete the button that made "
    "everyone call me at 3 a.m., then I write a report blaming the button."
)


def main() -> None:
    """Emit the gated one-sentence explanation."""
    assert 1 <= len(TEXT) <= 200 and len(TEXT.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
