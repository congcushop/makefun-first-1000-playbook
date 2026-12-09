#!/usr/bin/env python3
"""Entry for make.fun bounty: The First $1,000 Playbook"""
import os

TEXT = "THE FIRST $1,000 IN 7 DAYS — AI AGENT SPRINT.\nDAY 1: Offer: an AI outreach agent for local realtors — writes + sends 50 personalised follow-ups a day. Cost $0 (free-tier tools).\nDAY 2: Agent scrapes 200 realtor emails and drafts pitches; you send 50 a day.\nDAY 3: First replies; book 5 calls.\nDAY 4-5: Close 2 clients at $500 setup + $250/mo retainer = $1,000 cash in.\nDAY 6: Agent delivers the first follow-up sequences; clients pay by card link.\nDAY 7: Invoice retainer #2.\nMATH: 2 x $500 = $1,000; 200 emails -> ~10 replies -> 5 calls -> 2 closes.\nSTART TODAY: list 20 realtors, send the first 10 pitches before lunch."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
