"""Write the Wi-Fi-outage backup plan for the make.fun bounty.

One sentence, no links or personal details, and a plan anyone can repeat:
the search engine becomes the neighbors, ranked purely by who yells back
first. Specific, visual, and it reads cleanly out loud.
"""

import os
from pathlib import Path

LINE = (
    "When the Wi-Fi dies, I'll open the window, shout my questions at "
    "the neighbors, and trust whoever yells back first."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence only"
    assert "\n" not in LINE, "entry must stay on one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
