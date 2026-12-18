#!/usr/bin/env python3
"""Three calm steps between burnt rice and dinner."""
import os
from pathlib import Path

STEPS = (
    "1) Do not stir - the burn stays at the bottom like a secret. "
    "2) Lay a slice of bread on top, lid on, 10 minutes; it absorbs "
    "the smoke. 3) Serve from the top and call the crust 'toasted "
    "rice, chef's style.'"
)


def serve() -> None:
    where = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    where.mkdir(parents=True, exist_ok=True)
    assert 0 < len(STEPS) <= 280
    (where / "entry.txt").write_text(STEPS + "\n", encoding="utf-8")


if __name__ == "__main__":
    serve()
