#!/usr/bin/env python3
"""Apakah Semua Air Sama?

Writes one line answering whether all water is the same, and why,
to /output/entry.txt. Deterministic: the same line every run.
"""
import os

LINE = "Tidak — air yang sama di warteg jadi es teh manis Rp3 ribu, di mal Rp15 ribu; yang mahal bukan airnya, tempat duduknya."


def main() -> None:
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert len(line) <= 140, f"entry too long: {len(line)} chars"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
