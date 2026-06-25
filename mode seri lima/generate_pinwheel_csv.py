"""
generate_pinwheel_csv.py
Generate soal figural tipe "seri gambar bunga/pinwheel 3x3"
(meniru soal CPNS TIU gambar bunga/baling-baling dengan variasi rotasi & fill).

Layout soal:
    Grid 3×3 berisi gambar pinwheel. Beberapa sel bertanda "?" harus dijawab.
    Pola: setiap baris mengikuti transformasi yang konsisten 
    (rotasi, pergeseran fill kelopak, atau kombinasinya).

    5 pilihan jawaban (A-E), 1 benar dan 4 pengecoh.

Cara pakai:
    python generate_pinwheel_csv.py <jumlah_soal> <output.csv> [kode_prefix]
"""

import csv
import sys
import random

from pinwheel_gen import render_pinwheel_svg, PRESET_CONFIGS
from pinwheel_soal_builder import (
    build_grid_3x3, render_grid_svg, generate_distractors,
    shuffle_options, ROW_TRANSFORMS, generate_row_series,
)

FIELDNAMES = [
    "kode", "fraktal", "topik", "pertanyaan", "pilihan_a", "pilihan_b",
    "pilihan_c", "pilihan_d", "pilihan_e", "kunci_jawaban", "pembahasan",
    "pattern_atas", "pattern_kanan", "pattern_bawah", "pattern_kiri",
    "difficulty", "shape_type",
]

NARASI_SOAL = (
    "Carilah dari lima pilihan jawaban di bawah ini untuk melengkapi "
    "setiap seri gambar yang diberikan!"
)

PEMBAHASAN_TEMPLATE = (
    "Soal ini menguji kemampuan mengenali pola seri figural. "
    "Pada grid 3×3, setiap baris mengikuti pola transformasi: {transform_desc}. "
    "Dengan menerapkan pola tersebut, sel yang bertanda (?) seharusnya berisi "
    "gambar dengan konfigurasi: rotasi={rotation}°, pola fill kelopak={fills}. "
    "Jawaban yang benar adalah opsi {kunci}."
)

DIFFICULTY_MAP = {
    0: "mudah",   # simple rotation only
    1: "mudah",
    2: "sedang",  # fill shift only
    3: "sedang",
    4: "sedang",
    5: "sedang",
    6: "sulit",   # rotation + fill shift combo
    7: "sulit",
    8: "sulit",   # invert fills
    9: "sulit",   # rotation + invert
}


def build_row(kode, fraktal, seed):
    """Build satu baris CSV (= 1 soal)."""
    rng = random.Random(seed)
    
    # Build grid 3x3
    grid, transform_desc, target_pos = build_grid_3x3(seed=seed)
    
    # Tentukan posisi "?" - gunakan 2 posisi supaya mirip soal asli
    # tapi hanya 1 yang ditanyakan
    target_row, target_col = target_pos
    
    # Tambah 1 posisi "?" tambahan untuk variasi visual
    other_positions = [(r, c) for r in range(3) for c in range(3) 
                       if (r, c) != target_pos and c > 0]
    second_target = rng.choice(other_positions) if other_positions else None
    
    target_positions = [target_pos]
    if second_target:
        target_positions.append(second_target)
    
    # Jawaban benar = config di posisi target
    correct_config = grid[target_row][target_col]
    
    # Cari transform func
    transform_idx = seed % len(ROW_TRANSFORMS)
    transform_func = ROW_TRANSFORMS[transform_idx][0]
    
    # Generate distractors
    distractor_configs = generate_distractors(correct_config, transform_func, rng, n=4)
    
    # Render grid SVG (dengan "?" di posisi target)
    grid_html = render_grid_svg(grid, target_positions)
    
    # Render correct SVG
    correct_svg = render_pinwheel_svg(correct_config)
    
    # Shuffle options
    opsi, kunci = shuffle_options(correct_svg, correct_config, distractor_configs, seed=seed + 1)
    
    # Build pertanyaan
    pertanyaan = NARASI_SOAL + "\n" + grid_html
    
    # Difficulty
    difficulty = DIFFICULTY_MAP.get(transform_idx, "sedang")
    
    # Pembahasan
    pembahasan = PEMBAHASAN_TEMPLATE.format(
        transform_desc=transform_desc,
        rotation=correct_config["rotation"],
        fills=correct_config["fills"],
        kunci=kunci.upper(),
    )
    
    row = {
        "kode": kode,
        "fraktal": fraktal,
        "topik": "Figural - Seri Pola Pinwheel 3x3",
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
        "difficulty": difficulty,
        "shape_type": "pinwheel",
    }
    return row


def main(jumlah_soal, output_csv, kode_prefix="TIU-6"):
    rng = random.Random(77777)
    rows = []
    for i in range(jumlah_soal):
        kode = f"{kode_prefix}{i+1:03d}"
        fraktal = str(600 + i + 1)
        seed = rng.randint(1, 10_000_000)
        row = build_row(kode, fraktal, seed)
        rows.append(row)
    
    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)
    
    print(f"Selesai. {len(rows)} soal pinwheel berhasil di-generate -> {output_csv}")
    for r in rows:
        print(f"  {r['kode']} | kunci={r['kunci_jawaban']} | diff={r['difficulty']}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Pemakaian: python generate_pinwheel_csv.py <jumlah_soal> <output.csv> [kode_prefix]")
        sys.exit(1)
    jumlah = int(sys.argv[1])
    output = sys.argv[2]
    prefix = sys.argv[3] if len(sys.argv) > 3 else "TIU-6"
    main(jumlah, output, prefix)
