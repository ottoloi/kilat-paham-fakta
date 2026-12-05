#!/usr/bin/env python3
"""Ambil fakta Kilat Paham dari folder fakta/.

Contoh pakai:
    python3 ambil_fakta.py            -> tampilkan daftar semua fakta
    python3 ambil_fakta.py --acak     -> pilih satu fakta acak + caption-nya
    python3 ambil_fakta.py --nomor 9  -> tampilkan fakta nomor 9
"""

import argparse
import random
import re
import sys
from pathlib import Path

FOLDER_FAKTA = Path(__file__).parent / "fakta"


def daftar_fakta():
    berkas = sorted(FOLDER_FAKTA.glob("fakta-*.md"))
    hasil = []
    for b in berkas:
        cocok = re.match(r"fakta-(\d+)-", b.name)
        if not cocok:
            continue
        judul = b.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        hasil.append((int(cocok.group(1)), judul, b))
    return hasil


def ambil_caption(berkas: Path) -> str:
    teks = berkas.read_text(encoding="utf-8")
    cocok = re.search(r"## Caption siap posting\s*\n(.*?)(?=\n## |\Z)", teks, re.S)
    if not cocok:
        return "(caption tidak ditemukan)"
    return cocok.group(1).strip().strip(">").strip()


def main():
    parser = argparse.ArgumentParser(description="Ambil fakta Kilat Paham.")
    parser.add_argument("--acak", action="store_true", help="pilih satu fakta acak")
    parser.add_argument("--nomor", type=int, help="tampilkan fakta dengan nomor ini")
    args = parser.parse_args()

    fakta = daftar_fakta()
    if not fakta:
        print("Folder fakta/ kosong.", file=sys.stderr)
        return 1

    if args.acak:
        nomor, judul, berkas = random.choice(fakta)
        print(f"{judul}\n")
        print(ambil_caption(berkas))
        return 0

    if args.nomor:
        for nomor, judul, berkas in fakta:
            if nomor == args.nomor:
                print(berkas.read_text(encoding="utf-8"))
                return 0
        print(f"Fakta nomor {args.nomor} tidak ada.", file=sys.stderr)
        return 1

    print(f"Total {len(fakta)} fakta Kilat Paham:\n")
    for nomor, judul, _ in fakta:
        print(f"{nomor:>3}. {judul}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
