"""
generate_csv.py
Convert file JSON berisi banyak soal figural (pola 0/1) menjadi CSV final
siap-import ke sistem tryout, format OPSI 1 (SVG inline di field pertanyaan/pilihan_a-e).

Cara pakai:
    python3 generate_csv.py soal_pola.json soal_output.csv

Format input JSON (lihat contoh soal_pola_contoh.json):
[
  {
    "kode": "TIU-101",
    "fraktal": "101",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
        {"row1": {"shape": "heart", "cells": [0,0,0]}, "row2": {...}, "row3": {...}},
        {...frame 2...},
        {...frame 3...}
    ],
    "pilihan": {
        "a": {...pattern...},
        "b": {...pattern...},
        "c": {...pattern...},
        "d": {...pattern...},
        "e": {...pattern...}
    },
    "kunci_jawaban": "a",
    "pembahasan": "...",
    "difficulty": "sedang",
    "shape_type": "custom-symbol"
  },
  ... (soal lainnya)
]
"""

import json
import csv
import sys
from svg_gen import generate_box_svg

FIELDNAMES = [
    "kode", "fraktal", "topik", "pertanyaan", "pilihan_a", "pilihan_b",
    "pilihan_c", "pilihan_d", "pilihan_e", "kunci_jawaban", "pembahasan",
    "pattern_atas", "pattern_kanan", "pattern_bawah", "pattern_kiri",
    "difficulty", "shape_type",
]


def build_row(soal, frame_shape="square"):
    frames_svg = []
    for i, frame_pattern in enumerate(soal["frames"], start=1):
        svg = generate_box_svg(frame_pattern, frame_shape=frame_shape)
        frames_svg.append(f"<!-- FRAME{i} -->{svg}")

    pertanyaan = soal.get("narasi_soal", "Manakah kotak yang melanjutkan pola tersebut?")
    pertanyaan_full = pertanyaan + "\n" + "\n".join(frames_svg)

    pilihan_svg = {}
    for opt in ["a", "b", "c", "d", "e"]:
        if opt in soal["pilihan"]:
            pilihan_svg[opt] = generate_box_svg(soal["pilihan"][opt], frame_shape=frame_shape)
        else:
            pilihan_svg[opt] = ""

    row = {
        "kode": soal.get("kode", ""),
        "fraktal": soal.get("fraktal", ""),
        "topik": soal.get("topik", "Figural - Pola Pengisian Simbol"),
        "pertanyaan": pertanyaan_full,
        "pilihan_a": pilihan_svg["a"],
        "pilihan_b": pilihan_svg["b"],
        "pilihan_c": pilihan_svg["c"],
        "pilihan_d": pilihan_svg["d"],
        "pilihan_e": pilihan_svg["e"],
        "kunci_jawaban": soal.get("kunci_jawaban", ""),
        "pembahasan": soal.get("pembahasan", ""),
        "pattern_atas": soal.get("pattern_atas", 0),
        "pattern_kanan": soal.get("pattern_kanan", 0),
        "pattern_bawah": soal.get("pattern_bawah", 0),
        "pattern_kiri": soal.get("pattern_kiri", 0),
        "difficulty": soal.get("difficulty", "sedang"),
        "shape_type": soal.get("shape_type", "custom-symbol"),
    }
    return row


def validate_soal(soal, idx):
    """Validasi dasar supaya error ketahuan sebelum generate, bukan sesudah."""
    errors = []
    if "frames" not in soal or not isinstance(soal["frames"], list) or len(soal["frames"]) == 0:
        errors.append("field 'frames' kosong atau tidak ada")
    if "pilihan" not in soal or not isinstance(soal["pilihan"], dict):
        errors.append("field 'pilihan' kosong atau tidak ada")
    else:
        for opt in ["a", "b", "c", "d", "e"]:
            if opt not in soal["pilihan"]:
                errors.append(f"pilihan '{opt}' tidak ditemukan")
    kunci = soal.get("kunci_jawaban", "").lower()
    if kunci not in ["a", "b", "c", "d", "e"]:
        errors.append(f"kunci_jawaban tidak valid: '{kunci}'")
    if errors:
        print(f"[SOAL #{idx}] PERINGATAN: {'; '.join(errors)}")
    return len(errors) == 0


def main(input_json, output_csv, frame_shape="square"):
    with open(input_json, "r", encoding="utf-8") as f:
        soal_list = json.load(f)

    if not isinstance(soal_list, list):
        soal_list = [soal_list]

    rows = []
    skipped = 0
    for idx, soal in enumerate(soal_list, start=1):
        ok = validate_soal(soal, idx)
        if not ok:
            skipped += 1
            continue
        try:
            row = build_row(soal, frame_shape=frame_shape)
            rows.append(row)
        except Exception as e:
            print(f"[SOAL #{idx}] GAGAL generate SVG: {e}")
            skipped += 1

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nSelesai. {len(rows)} soal berhasil di-generate, {skipped} dilewati.")
    print(f"Output: {output_csv}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Pemakaian: python3 generate_csv.py <input.json> <output.csv> [frame_shape]")
        sys.exit(1)
    frame_shape = sys.argv[3] if len(sys.argv) > 3 else "square"
    main(sys.argv[1], sys.argv[2], frame_shape)
