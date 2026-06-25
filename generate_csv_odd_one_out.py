"""
generate_csv_odd_one_out.py
Generate banyak soal tipe "odd one out" (cari yang tidak sekelompok) sekaligus,
langsung ke CSV format siap-import (field sama seperti soal_output sebelumnya:
kode, fraktal, topik, pertanyaan, pilihan_a-e, kunci_jawaban, pembahasan, dst).

Cara pakai:
    python3 generate_csv_odd_one_out.py <jumlah_soal> <output.csv> [kode_awal]

Contoh:
    python3 generate_csv_odd_one_out.py 30 soal_odd_batch1.csv TIU-301

Setiap soal otomatis memilih salah satu dari 3 rule yang tersedia secara acak/merata,
dengan seed berbeda-beda supaya tidak ada 2 soal yang identik.
"""

import csv
import sys
import random

from composite_gen import generate_composite_svg
from odd_one_out import generate_odd_one_out_soal, shuffle_odd_options, RULE_REGISTRY

FIELDNAMES = [
    "kode", "fraktal", "topik", "pertanyaan", "pilihan_a", "pilihan_b",
    "pilihan_c", "pilihan_d", "pilihan_e", "kunci_jawaban", "pembahasan",
    "pattern_atas", "pattern_kanan", "pattern_bawah", "pattern_kiri",
    "difficulty", "shape_type",
]

NARASI_SOAL = (
    "Diantara lima pilihan gambar yang disajikan, carilah satu gambar yang "
    "TIDAK memiliki kesamaan pola dengan empat gambar lain!"
)

RULE_DESCRIPTIONS = {
    "two_outline_plus_small_solid": (
        "Empat gambar terdiri dari dua bentuk garis (outline) besar yang saling "
        "tumpang tindih di bagian atas, ditambah satu bentuk kecil berwarna hitam "
        "solid. Gambar jawaban berbeda karena posisi bentuk solid dan outline-nya "
        "terbalik (bentuk solid di atas, bentuk outline di bawah)."
    ),
    "sharp_angular_overlap": (
        "Empat gambar tersusun dari bentuk-bentuk bersudut tajam (segitiga, wajik, "
        "atau panah) yang saling tumpang tindih. Gambar jawaban berbeda karena hanya "
        "terdiri dari bentuk lengkung (lingkaran) tanpa sudut tajam sama sekali."
    ),
    "dense_jagged_cluster": (
        "Empat gambar terdiri dari kumpulan bentuk bersudut banyak (seperti panah/kilat) "
        "yang saling tumpang tindih rapat, dengan satu bagian berwarna hitam solid. "
        "Gambar jawaban berbeda karena bentuk-bentuknya tersebar longgar (tidak "
        "tumpang tindih) dan semuanya hanya garis outline tanpa bagian solid."
    ),
}

DIFFICULTY_BY_RULE = {
    "two_outline_plus_small_solid": "sedang",
    "sharp_angular_overlap": "sedang",
    "dense_jagged_cluster": "sulit",
}


def build_row(kode, fraktal, rule_name, seed):
    soal = generate_odd_one_out_soal(rule_name, seed=seed)
    shuffled, kunci = shuffle_odd_options(soal["options_raw"], seed=seed + 1)

    svgs = [generate_composite_svg(layers) for layers in shuffled]
    pilihan_svg = {opt: svgs[i] for i, opt in enumerate(["a", "b", "c", "d", "e"])}

    row = {
        "kode": kode,
        "fraktal": fraktal,
        "topik": "Figural - Cari Pola Berbeda (Odd One Out)",
        "pertanyaan": NARASI_SOAL,
        "pilihan_a": pilihan_svg["a"],
        "pilihan_b": pilihan_svg["b"],
        "pilihan_c": pilihan_svg["c"],
        "pilihan_d": pilihan_svg["d"],
        "pilihan_e": pilihan_svg["e"],
        "kunci_jawaban": kunci,
        "pembahasan": RULE_DESCRIPTIONS[rule_name] + f" Jawaban yang benar adalah opsi {kunci.upper()}.",
        "pattern_atas": 0,
        "pattern_kanan": 0,
        "pattern_bawah": 0,
        "pattern_kiri": 0,
        "difficulty": DIFFICULTY_BY_RULE[rule_name],
        "shape_type": "custom-symbol",
    }
    return row


def main(jumlah_soal, output_csv, kode_prefix="TIU-3"):
    rules = list(RULE_REGISTRY.keys())
    rng = random.Random(12345)  # seed master untuk pemilihan rule & seed tiap soal

    rows = []
    for i in range(jumlah_soal):
        rule_name = rules[i % len(rules)]  # distribusi merata bergilir antar rule
        kode = f"{kode_prefix}{i+1:03d}"
        fraktal = str(300 + i + 1)
        seed = rng.randint(1, 10_000_000)
        row = build_row(kode, fraktal, rule_name, seed)
        rows.append(row)

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Selesai. {len(rows)} soal berhasil di-generate -> {output_csv}")
    # ringkasan distribusi rule
    from collections import Counter
    counts = Counter(rules[i % len(rules)] for i in range(jumlah_soal))
    for r, c in counts.items():
        print(f"  - {r}: {c} soal")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Pemakaian: python3 generate_csv_odd_one_out.py <jumlah_soal> <output.csv> [kode_prefix]")
        sys.exit(1)
    jumlah = int(sys.argv[1])
    output = sys.argv[2]
    prefix = sys.argv[3] if len(sys.argv) > 3 else "TIU-3"
    main(jumlah, output, prefix)
