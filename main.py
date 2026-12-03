#!/usr/bin/env python3
"""Variant C: the laptop as a passive-aggressive coworker who kept receipts.

v5 (FINAL): v4 tightened with a callback — "you dismissed every one" echoes
in "every one says: I told you so". Warnings are the scene, the dismissals
are the user's crime, dying at 1% is the stake, and the receipts deliver
the deadpan "I told you so". First person throughout; the laptop owns the
line, its battery, its user and its last moment.
"""
import os
import shutil

LINE = "I warned you at 20%, at 10%, at 5% — you dismissed every one. Now I'm dying at one percent. I kept the receipts, and every one says: I told you so."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(here, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
