"""
generate_tipe4_csv.py
Tipe soal baru: 5 kotak berjejer, kotak ke-4 kosong (?), cari jawaban dari 5 opsi.

Layout tampilan:
  [K1] [K2] [K3] [?] [K5]
   diketahui    soal  petunjuk

Setiap kotak = grid 3 baris x 3 kolom (sama seperti tipe grid biasa).
Memanfaatkan svg_gen.py untuk rendering.

Cara pakai:
    python3 generate_tipe4_csv.py <jumlah_soal> <output.csv> [kode_awal]
"""

import sys
import csv
import random
from svg_gen import generate_box_svg

FIELDNAMES = [
    "kode", "fraktal", "topik", "pertanyaan", "pilihan_a", "pilihan_b",
    "pilihan_c", "pilihan_d", "pilihan_e", "kunci_jawaban", "pembahasan",
    "pattern_atas", "pattern_kanan", "pattern_bawah", "pattern_kiri",
    "difficulty", "shape_type",
]

SHAPES = ["heart", "diamond", "cross", "square", "triangle", "circle", "star", "arrow"]

# ─── 5-step cell pattern definitions ───
# Each pattern: (name, [f1, f2, f3, f4, f5], desc, difficulty)

PATTERNS_5 = []  # each is (cells_seq, desc, diff) where cells_seq = [c1, c2, c3, c4, c5]

def add(name, seq, desc, diff):
    PATTERNS_5.append((name, seq, desc, diff))

# Fill left
add("fill_left", [[0,0,0],[1,0,0],[1,1,0],[1,1,1],[1,1,1]],
    "Mengisi dari kiri: setiap langkah 1 sel terisi dari kiri (0→1→2→3→3).", "mudah")
add("fill_left2", [[0,0,0],[0,0,0],[1,0,0],[1,1,0],[1,1,1]],
    "Mengisi dari kiri dengan jeda: kosong 2 langkah, lalu mengisi (0→0→1→2→3).", "sedang")

# Fill right
add("fill_right", [[0,0,0],[0,0,1],[0,1,1],[1,1,1],[1,1,1]],
    "Mengisi dari kanan: setiap langkah 1 sel terisi dari kanan (0→1→2→3→3).", "mudah")
add("fill_right2", [[0,0,0],[0,0,0],[0,0,1],[0,1,1],[1,1,1]],
    "Mengisi dari kanan dengan jeda: kosong 2 langkah lalu mengisi (0→0→1→2→3).", "sedang")

# Shift right (cyclic 3, then continues)
add("shift_right", [[1,0,0],[0,1,0],[0,0,1],[1,0,0],[0,1,0]],
    "Bergerak ke kanan sirkuler: posisi terisi bergeser (kiri→tengah→kanan→kiri→tengah).", "sedang")

# Shift left (cyclic)
add("shift_left", [[0,0,1],[0,1,0],[1,0,0],[0,0,1],[0,1,0]],
    "Bergerak ke kiri sirkuler: posisi terisi bergeser (kanan→tengah→kiri→kanan→tengah).", "sedang")

# Alternating
add("alternating", [[1,0,0],[0,1,0],[1,0,0],[0,1,0],[1,0,0]],
    "Berselang-seling antara [1,0,0] dan [0,1,0].", "mudah")
add("alternating2", [[1,0,1],[0,1,0],[1,0,1],[0,1,0],[1,0,1]],
    "Berselang-seling antara [1,0,1] dan [0,1,0].", "sedang")

# Decrease from right
add("decr_right", [[1,1,1],[1,1,0],[1,0,0],[0,0,0],[0,0,0]],
    "Menyusut dari kanan: kehilangan 1 sel dari kanan (3→2→1→0→0).", "mudah")

# Decrease from left
add("decr_left", [[1,1,1],[0,1,1],[0,0,1],[0,0,0],[0,0,0]],
    "Menyusut dari kiri: kehilangan 1 sel dari kiri (3→2→1→0→0).", "mudah")

# Fill both ends
add("fill_ends", [[0,0,0],[1,0,1],[1,1,1],[1,1,1],[1,1,1]],
    "Mengisi dari kedua ujung: kosong→kedua ujung→penuh (0→2→3→3→3).", "sedang")

# Center spread
add("center", [[0,0,0],[0,1,0],[1,1,1],[1,1,1],[1,1,1]],
    "Menyebar dari tengah: kosong→tengah→penuh (0→1→3→3→3).", "sedang")

# Block shift (2 cells)
add("block_right", [[1,1,0],[0,1,1],[1,1,0],[0,1,1],[1,1,0]],
    "Blok 2 sel bergeser ke kanan lalu kembali (sirkuler 2 langkah).", "sedang")
add("block_left", [[0,1,1],[1,1,0],[0,1,1],[1,1,0],[0,1,1]],
    "Blok 2 sel bergeser ke kiri lalu kembali (sirkuler 2 langkah).", "sedang")

# Hop: appear-disappear
add("hop_right", [[1,0,0],[0,0,0],[0,0,1],[0,0,0],[1,0,0]],
    "Melompat: kiri→kosong→kanan→kosong→kiri.", "sulit")
add("hop_left", [[0,0,1],[0,0,0],[1,0,0],[0,0,0],[0,0,1]],
    "Melompat: kanan→kosong→kiri→kosong→kanan.", "sulit")

# All-but-one rotating
add("all_but_one", [[0,1,1],[1,0,1],[1,1,0],[0,1,1],[1,0,1]],
    "Semua kecuali satu berputar: kosong bergeser (kiri→tengah→kanan→kiri→tengah).", "sulit")

# Constant patterns
add("constant_empty", [[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0]],
    "Selalu kosong sepanjang 5 langkah.", "mudah")
add("constant_filled", [[1,1,1],[1,1,1],[1,1,1],[1,1,1],[1,1,1]],
    "Selalu penuh sepanjang 5 langkah.", "mudah")

# ─── Row combo definitions ───
# Each soal has 2-3 rows, each row picks a pattern.
# The answer is the 4th frame (index 3 in the 5-step sequence).

def pick_distractors(correct_cells, used_patterns, rng):
    """Generate up to 4 wrong cell patterns."""
    all_possible = [[1,0,0],[0,1,0],[0,0,1],[1,1,0],[0,1,1],[1,0,1],[1,1,1],[0,0,0]]
    used = {tuple(correct_cells)}
    for p in used_patterns:
        if isinstance(p, list):
            used.add(tuple(p))
    candidates = [c for c in all_possible if tuple(c) not in used]
    rng.shuffle(candidates)
    return candidates[:4]

def build_soal(kode, fraktal, rows_def, diff, pembahasan, seed_offset=0):
    """
    rows_def: list of (shape_name, pattern_name)
    pattern_name: key in PATTERNS_5
    
    Returns dict ready for CSV row.
    """
    rng = random.Random(int(kode.split("-")[1]) * 13 + seed_offset)
    
    # Lookup patterns
    row_patterns = []
    for shape_name, pat_name in rows_def:
        found = [p for p in PATTERNS_5 if p[0] == pat_name]
        if not found:
            raise ValueError(f"Pattern '{pat_name}' not found")
        row_patterns.append((shape_name, found[0]))
    
    n_rows = len(rows_def)
    
    # Build 5 frames
    all_frames = []
    for fi in range(5):
        frame = {}
        for ri, (shape, (pname, seq, desc, pdiff)) in enumerate(row_patterns, 1):
            frame[f"row{ri}"] = {"shape": shape, "cells": seq[fi]}
        all_frames.append(frame)
    
    # Frames to show: 0,1,2,4 (skip frame 3 = index 3, which is the question)
    shown_indices = [0, 1, 2, 4]  # frame 4 (index 4) shown as clue
    shown_svgs = []
    for idx in shown_indices:
        label = f"K{idx+1}" if idx < 4 else "K5"
        svg = generate_box_svg(all_frames[idx], label=label)
        shown_svgs.append(svg)
    
    # Placeholder for the missing frame 4
    placeholder_svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" height="100%">'
        f'<rect x="20" y="20" width="360" height="360" fill="none" stroke="#888" stroke-width="3" stroke-dasharray="8,8"/>'
        f'<text x="200" y="210" font-size="72" text-anchor="middle" fill="#aaa" font-weight="bold">?</text>'
        f'</svg>'
    )
    
    # Build pertanyaan: show K1 K2 K3 ? K5 in order
    pertanyaan = (
        "Perhatikan pola lima kotak figural berikut. "
        "Tentukan kotak yang tepat untuk mengisi posisi kotak ke-4 yang kosong (bertanda ?).\n"
        f"{shown_svgs[0]}\n{shown_svgs[1]}\n{shown_svgs[2]}\n{placeholder_svg}\n{shown_svgs[3]}"
    )
    
    # Correct answer = frame 4 (index 3)
    correct_frame = all_frames[3]
    
    # Generate distractors per row
    row_distractors = []
    for ri, (shape, (pname, seq, desc, pdiff)) in enumerate(row_patterns, 1):
        used = [s[ri-1] if isinstance(s, list) else None for s in seq]
        correct_cells = seq[3]
        dists = pick_distractors(correct_cells, seq, rng)
        row_distractors.append(dists)
    
    # Build 5 options (1 correct + 4 wrong)
    # Ensure at least one row differs from correct
    options = {}
    opt_labels = ["a", "b", "c", "d", "e"]
    correct_pos = rng.randint(0, 4)
    
    for oi, label in enumerate(opt_labels):
        if oi == correct_pos:
            opt_frame = correct_frame
        else:
            opt_frame = {}
            for ri, (shape, (pname, seq, desc, pdiff)) in enumerate(row_patterns, 1):
                # 70% chance to make this row wrong
                if rng.random() < 0.7:
                    dists = row_distractors[ri-1]
                    wrong_cells = dists[(oi + ri * 2) % len(dists)]
                else:
                    wrong_cells = seq[3]
                opt_frame[f"row{ri}"] = {"shape": shape, "cells": wrong_cells}
        options[label] = opt_frame
    
    kunci = opt_labels[correct_pos]
    
    # Enhance pembahasan with per-row pattern descriptions
    detail = []
    for ri, (shape, (pname, seq, desc, pdiff)) in enumerate(row_patterns, 1):
        detail.append(f"Baris {ri} ({shape}): {desc}")
    pembahasan_full = pembahasan + "\n" + "\n".join(detail)
    
    row = {
        "kode": kode,
        "fraktal": fraktal,
        "topik": "Figural - Pola 5 Langkah",
        "pertanyaan": pertanyaan,
        "pilihan_a": generate_box_svg(options["a"], label="?"),
        "pilihan_b": generate_box_svg(options["b"], label="?"),
        "pilihan_c": generate_box_svg(options["c"], label="?"),
        "pilihan_d": generate_box_svg(options["d"], label="?"),
        "pilihan_e": generate_box_svg(options["e"], label="?"),
        "kunci_jawaban": kunci,
        "pembahasan": pembahasan_full,
        "pattern_atas": 0,
        "pattern_kanan": 0,
        "pattern_bawah": 0,
        "pattern_kiri": 0,
        "difficulty": diff,
        "shape_type": "custom-symbol",
    }
    return row


# ─── Main generator ───

def main(jumlah_soal, output_csv, kode_prefix="TIU-4"):
    rng = random.Random(54321)
    soal_list = []
    
    # 20 pre-defined soal definitions
    soal_defs = [
        # (rows_def, diff, pembahasan)
        ([("heart","fill_left"),("heart","fill_left"),("heart","fill_left")], "mudah",
         "Semua baris mengisi dari kiri. Setiap langkah, satu sel dari kiri terisi hingga penuh di langkah 4."),
        ([("diamond","fill_right"),("diamond","fill_right")], "mudah",
         "Semua baris mengisi dari kanan. Setiap langkah satu sel dari kanan terisi."),
        ([("cross","shift_right"),("cross","shift_right")], "sedang",
         "Semua baris bergeser ke kanan sirkuler. Pola berulang setiap 3 langkah."),
        ([("square","decr_right"),("square","constant_empty")], "mudah",
         "Baris 1 menyusut dari kanan (3→2→1→0→0). Baris 2 selalu kosong."),
        ([("triangle","alternating"),("triangle","alternating")], "mudah",
         "Kedua baris berselang-seling antara [1,0,0] dan [0,1,0]."),
        ([("circle","fill_ends"),("circle","constant_filled")], "sedang",
         "Baris 1 mengisi dari kedua ujung. Baris 2 selalu penuh."),
        ([("star","center"),("star","center")], "sedang",
         "Kedua baris menyebar dari tengah: kosong→tengah→penuh."),
        ([("arrow","block_right"),("arrow","block_right")], "sedang",
         "Kedua baris: blok 2 sel bergeser ke kanan lalu kembali."),
        ([("heart","fill_left"),("diamond","shift_right"),("cross","decr_right")], "sulit",
         "Tiga baris dengan pola berbeda: baris 1 mengisi kiri, baris 2 shift kanan, baris 3 menyusut kanan."),
        ([("square","alternating2"),("triangle","hop_right")], "sulit",
         "Baris 1 alternating [1,0,1]/[0,1,0]. Baris 2 melompat: kiri→kosong→kanan→kosong→kiri."),
        ([("star","fill_right2"),("star","fill_right2")], "sedang",
         "Kedua baris mengisi dari kanan dengan jeda 2 langkah awal kosong."),
        ([("circle","shift_left"),("diamond","shift_left")], "sedang",
         "Kedua baris bergeser ke kiri sirkuler."),
        ([("cross","decr_left"),("cross","constant_empty")], "mudah",
         "Baris 1 menyusut dari kiri. Baris 2 selalu kosong."),
        ([("triangle","all_but_one"),("triangle","all_but_one")], "sulit",
         "Kedua baris pola 'semua kecuali satu' berputar: kosong bergeser (kiri→tengah→kanan→kiri→tengah)."),
        ([("circle","hop_left"),("star","hop_left")], "sulit",
         "Kedua baris melompat: kanan→kosong→kiri→kosong→kanan."),
        ([("diamond","block_left"),("diamond","block_left")], "sedang",
         "Kedua baris: blok 2 sel bergeser ke kiri lalu kembali."),
        ([("arrow","fill_left"),("square","fill_right")], "sedang",
         "Baris 1 mengisi dari kiri, baris 2 mengisi dari kanan. Keduanya penuh di langkah 4."),
        ([("heart","alternating"),("cross","alternating2"),("diamond","shift_right")], "sulit",
         "Tiga baris: baris 1 alternating, baris 2 alternating [1,0,1]/[0,1,0], baris 3 shift kanan."),
        ([("square","center"),("circle","center"),("triangle","center")], "sedang",
         "Tiga baris semuanya menyebar dari tengah secara sinkron."),
        ([("star","fill_left"),("star","fill_left"),("star","fill_left")], "mudah",
         "Tiga baris semuanya mengisi dari kiri secara sinkron."),
    ]
    
    # Take first jumlah_soal definitions (repeat if needed)
    for i in range(jumlah_soal):
        idx = i % len(soal_defs)
        rows_def, diff, pembahasan = soal_defs[idx]
        kode = f"{kode_prefix}{i+1:03d}"
        fraktal = str(400 + i + 1)
        row = build_soal(kode, fraktal, rows_def, diff, pembahasan, seed_offset=i)
        soal_list.append(row)
    
    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(soal_list)
    
    print(f"Selesai. {len(soal_list)} soal tipe 4 berhasil di-generate -> {output_csv}")
    for r in soal_list:
        print(f"  {r['kode']} | kunci={r['kunci_jawaban']} | diff={r['difficulty']}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Pemakaian: python3 generate_tipe4_csv.py <jumlah_soal> <output.csv> [kode_prefix]")
        sys.exit(1)
    jumlah = int(sys.argv[1])
    output = sys.argv[2]
    prefix = sys.argv[3] if len(sys.argv) > 3 else "TIU-4"
    main(jumlah, output, prefix)
