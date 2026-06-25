"""
generate_overlay_csv.py
Generate soal figural tipe "gabungan 2 objek jadi 1" (overlay/superimpose),
meniru soal 14 SKD CPNS, langsung ke CSV format siap-import.

Konsep soal:
  3 baris pasangan (objek_atas, objek_bawah). Baris ke-2 (target) kolom
  hasil gabungannya diganti "?" → peserta memilih gabungan yang benar dari 5 opsi.
  Baris 1 & 3 berfungsi sebagai contoh (pasangan + hasil gabungannya sudah diisi).

  Layout grid 3×2 vertikal:
    [Pair 1]  [Gabungan 1]   ← CONTOH 1
    [Pair 2]  [?]            ← SOAL
    [Pair 3]  [Gabungan 3]   ← CONTOH 2

Cara pakai:
    python3 generate_overlay_csv.py <jumlah_soal> <output.csv> [kode_awal]
"""

import csv
import sys
import random

from overlay_gen import (
    OBJEK_POOL, render_gabungan, render_overlay_layout,
)
from overlay_soal_builder import (
    build_overlay_soal, render_distractors, shuffle_5_options
)

FIELDNAMES = [
    "kode", "fraktal", "topik", "pertanyaan", "pilihan_a", "pilihan_b",
    "pilihan_c", "pilihan_d", "pilihan_e", "kunci_jawaban", "pembahasan",
    "pattern_atas", "pattern_kanan", "pattern_bawah", "pattern_kiri",
    "difficulty", "shape_type",
]

NARASI_SOAL = "Apa isian yang tepat untuk melengkapi pola ini ?"

PEMBAHASAN_TEMPLATE = (
    "Soal ini menguji kemampuan mengenali pola penggabungan dua objek "
    "menjadi satu bentuk. Pasangan objek ({atas}, {bawah}) jika digabungkan "
    "(superimpose) menghasilkan bentuk yang merupakan tumpukan garis dari "
    "kedua objek tersebut dalam satu frame. Jawaban yang benar adalah opsi "
    "{kunci}."
)

DIFFICULTY = "sedang"

VB = 400


def build_pertanyaan(rows, options_svgs):
    """
    Render 1 SVG utuh: matriks 3x3 di atas, 5 opsi A-E horizontal di bawah.
    """
    target_idx = next(i for i, r in enumerate(rows) if r["is_target"])
    full_svg = render_overlay_layout(rows, target_idx, options_svgs)
    return NARASI_SOAL + "\n" + full_svg


def build_row(kode, fraktal, seed):
    rng = random.Random(seed)

    soal = build_overlay_soal(seed=seed)
    rows = soal["rows"]
    kunci_atas, kunci_bawah = soal["kunci_pasangan"]

    correct_svg = render_gabungan(kunci_atas, kunci_bawah, viewbox=VB)

    all_atas = [k for k, v in OBJEK_POOL.items() if v["kind"] == "atas"]
    all_bawah = [k for k, v in OBJEK_POOL.items() if v["kind"] == "bawah"]

    distractor_svgs = render_distractors(
        kunci_atas, kunci_bawah, rng,
        all_atas, all_bawah, n=4, viewbox=VB
    )

    opsi, kunci = shuffle_5_options(correct_svg, distractor_svgs, seed=seed + 1)

    ops_list = [opsi["a"], opsi["b"], opsi["c"], opsi["d"], opsi["e"]]
    pertanyaan = build_pertanyaan(rows, ops_list)
    pembahasan = PEMBAHASAN_TEMPLATE.format(
        atas=kunci_atas, bawah=kunci_bawah, kunci=kunci.upper()
    )

    row = {
        "kode": kode,
        "fraktal": fraktal,
        "topik": "Figural - Gabungan Objek (Overlay)",
        "pertanyaan": pertanyaan,
        "pilihan_a": opsi["a"],
        "pilihan_b": opsi["b"],
        "pilihan_c": opsi["c"],
        "pilihan_d": opsi["d"],
        "pilihan_e": opsi["e"],
        "kunci_jawaban": kunci,
        "pembahasan": pembahasan,
        "pattern_atas": 0,
        "pattern_kanan": 0,
        "pattern_bawah": 0,
        "pattern_kiri": 0,
        "difficulty": DIFFICULTY,
        "shape_type": "overlay-line",
    }
    return row


def main(jumlah_soal, output_csv, kode_prefix="TIU-5"):
    rng = random.Random(99999)
    rows = []
    for i in range(jumlah_soal):
        kode = f"{kode_prefix}{i+1:02d}"
        fraktal = str(500 + i + 1)
        seed = rng.randint(1, 10_000_000)
        row = build_row(kode, fraktal, seed)
        rows.append(row)

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Selesai. {len(rows)} soal overlay berhasil di-generate -> {output_csv}")
    for r in rows:
        print(f"  {r['kode']} | kunci={r['kunci_jawaban']}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Pemakaian: python3 generate_overlay_csv.py <jumlah_soal> <output.csv> [kode_awal]")
        sys.exit(1)
    jumlah = int(sys.argv[1])
    output = sys.argv[2]
    prefix = sys.argv[3] if len(sys.argv) > 3 else "TIU-5"
    main(jumlah, output, prefix)
