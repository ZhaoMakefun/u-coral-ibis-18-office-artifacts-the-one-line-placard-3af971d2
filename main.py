#!/usr/bin/env python3
# A museum placard for a stapler, catalogued as though it had been
# dug out of the ground centuries from now. Run this file and the
# placard lands in entry.txt, ready to be judged.

from os import environ
from pathlib import Path

PLACARD = "Catalogue No. 047: Stapler, pressed steel, c. 1997. Ritual jaw of the Accounts tribe, used to bind vows; donated by a manager who never returned."
LIMIT = 180


def emit_entry():
    line = PLACARD.strip()
    assert line, "placard must not be blank"
    assert len(line) <= LIMIT, f"placard runs {len(line)} characters, over the {LIMIT} limit"
    # A placard is one line by definition: reject any embedded newline.
    assert "\n" not in line and "\r" not in line, "placard must stay on a single line"
    line.encode("utf-8")
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line, encoding="utf-8")


emit_entry()
