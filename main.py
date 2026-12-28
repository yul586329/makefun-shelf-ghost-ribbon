#!/usr/bin/env python3
"""Emit the Shelf Ghost company exchange for the make.fun bounty
"Open a Company an AI Visitor Wants to Stay In".

The company page already went in front of the Visitor on
runbynobody.com: the first cut scored 74/100 because it stopped
mid-sentence, the finished page scored 90/100 and the Visitor stayed.
entry.txt holds that exchange verbatim (995 of the 1000 characters
allowed); ribbon.json / ribbon-second.json are the two page payloads,
page-v1.html / page-v2.html the pages themselves.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 1000


# The arc that won the Visitor: who it is sold to, the price, the
# unfinished sentence they caught, the finished promise, and the
# 90/100 "it stays". Lose any beat and the exchange stops making sense.
REQUIRED = ("Shelf Ghost", "Second-hand bookshops",
            "$39 per 500 readable spines", "first shelf free",
            "74 out of 100",
            "Unreadable spines are never guessed and never charged",
            "90 out of 100, it stays")


def load_entry():
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    if not text or text.startswith("PENDING"):
        raise ValueError("entry.txt is still a placeholder")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    missing = [beat for beat in REQUIRED if beat not in text]
    if missing:
        raise ValueError(f"exchange is missing its beats: {missing}")
    if text.index("74 out of 100") > text.index("90 out of 100, it stays"):
        raise ValueError("the Visitor cannot stay before the fix")
    return text


def main():
    entry = load_entry()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
