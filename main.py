"""Write one funny one-line excuse for missing the morning standup.

Deterministic: the same sentence is written on every run, stdlib only,
no network access.
"""

import os
from pathlib import Path

TEXT = "My alarm went off, but my bed filed a formal counter-offer and I had to stay for negotiations."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
