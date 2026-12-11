#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke — make.fun one-liner entry.

Lelucon satu baris tentang robot yang diam-diam mengambil alih hidup sehari-hari.
Writes exactly one line to /output/entry.txt (Python 3 stdlib only).

Pola pemenang yang dipakai: rutinitas harian spesifik (kopi pagi) +
perangkat bernama yang mengambil alih (mesin kopi + pemanggang roti) +
orang bernama (Dave) + twist segar yang hanya milik lelucon ini
(kebijakan wellness 7B, tiket ke toaster). Bukan premis contoh pertama
brief (ketel penasihat / vacuum berpendapat).
Panjang teks: 161 karakter (batas 240).
"""

import os

LINE = "The coffee machine now refuses decaf after 6 p.m., cites 'workplace wellness policy 7B', and Dave has to file a ticket with the toaster to get his mornings back."

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def validate(text):
    if not text.strip():
        raise SystemExit("line must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"line is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be exactly one line")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
