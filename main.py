"""One funny line, at most 280 characters: the excuse an umbrella
gives, in its own voice, for vanishing when it rained.
"""

import os
from pathlib import Path

MAX_CHARS = 280

# Final: specific grievance (left upside-down in puddles), then the
# twist — a new job as a satellite dish, where rain means receiving.
# The umbrella did not quit; it got promoted out of the weather.
TEXT = (
    "I didn't vanish — after years of being left upside-down in "
    "puddles, I accepted a job as a satellite dish; at least now "
    "when it rains, I'm the one receiving."
)

assert "\n" not in TEXT
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
