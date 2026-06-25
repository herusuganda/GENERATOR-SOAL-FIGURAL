import csv
import sys
import random

from overlay_simple_gen import render_simple_svg
from overlay_simple_soal_builder import (
    build_overlay_simple_soal, render_distractors, shuffle_5_options,
)

FIELDNAMES = [
    "kode", "fraktal", "topik", "pertanyaan", "pilihan_a", "pilihan_b",
    "pilihan_c", "pilihan_d", "pilihan_e", "kunci_jawaban", "pembahasan",
    "pattern_atas", "pattern_kanan", "pattern_bawah", "pattern_kiri",
    "difficulty", "shape_type",
]

NARASI_SOAL = (
    "Carilah dari lima pilihan jawaban di bawah ini untuk melengkapi gambar yang "
    "ditandai tanda tanya (?), sesuai pola yang berlaku pada baris-baris lainnya!"
)


def _cell(shapes, is_question=False):
    if is_question:
        svg = (
            f'<svg viewBox="0 0 120 120">'
            f'<text x="60" y="74" font-size="44" text-anchor="middle" fill="#aaa" font-weight="bold">?</text>'
            f'</svg>'
        )
    else:
        svg = render_simple_svg(shapes, viewbox=120)
    return f'<div class="cell">{svg}</div>'


def build_pertanyaan_html(rows):
    matriks = '<div class="matriks">\n'
    for i, row in enumerate(rows):
        a, b = row["shape_a"], row["shape_b"]
        matriks += _cell([a])
        matriks += _cell([b])
        if row["is_target"]:
            matriks += _cell(None, is_question=True)
        else:
            matriks += _cell([a, b])
        matriks += '\n'
    matriks += '</div>'
    return NARASI_SOAL + '\n' + matriks


def build_opsi_html(opsi_dict):
    parts = ['<div class="opsi">']
    for lbl in ["a", "b", "c", "d", "e"]:
        svg = opsi_dict[lbl].replace('viewBox="0 0 120 120"', 'viewBox="0 0 80 80"')
        parts.append(
            f'<div class="opsi-item">'
            f'<div class="box">{svg}</div>'
            f'<span class="label-opsi">{lbl.upper()}</span>'
            f'</div>'
        )
    parts.append('</div>')
    return " ".join(parts)


def build_row(kode, fraktal, seed):
    rng = random.Random(seed)
    target_row = rng.randint(0, 2)

    soal = build_overlay_simple_soal(seed=seed, target_row=target_row)
    kunci_a, kunci_b = soal["kunci_pair"]

    correct_svg = render_simple_svg([kunci_a, kunci_b], viewbox=120)
    rng_dist = random.Random(seed + 1000)
    distractors = render_distractors(kunci_a, kunci_b, rng_dist, n=4)
    for i, d in enumerate(distractors):
        distractors[i] = d
    opsi, kunci = shuffle_5_options(correct_svg, distractors, seed=seed + 2000)

    pertanyaan = build_pertanyaan_html(soal["rows"]) + "\n" + build_opsi_html(opsi)

    pembahasan = (
        f"Pada setiap baris, gambar kolom ketiga merupakan hasil penggabungan "
        f"(superimpose) dari gambar kolom pertama dan kolom kedua. "
        f"Baris target: {kunci_a} + {kunci_b} digabung. "
        f"Opsi-opsi lain salah karena merupakan kombinasi shape yang berbeda. "
        f"Jawaban yang benar adalah opsi {kunci.upper()}."
    )

    row = {
        "kode": kode,
        "fraktal": fraktal,
        "topik": "Figural - Overlay Shape Sederhana",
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
        "difficulty": "sedang",
        "shape_type": "overlay-simple",
    }
    return row


def main(jumlah_soal, output_csv, kode_prefix="TIU-7"):
    rng = random.Random(55555)
    rows = []
    for i in range(jumlah_soal):
        kode = f"{kode_prefix}{i+1:02d}"
        fraktal = str(700 + i + 1)
        seed = rng.randint(1, 10_000_000)
        row = build_row(kode, fraktal, seed)
        rows.append(row)

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Selesai. {len(rows)} soal overlay simple berhasil di-generate -> {output_csv}")
    for r in rows:
        print(f"  {r['kode']} | kunci={r['kunci_jawaban']}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Pemakaian: python3 generate_csv_overlay_simple.py <jumlah_soal> <output.csv> [kode_prefix]")
        sys.exit(1)
    jumlah = int(sys.argv[1])
    output = sys.argv[2]
    prefix = sys.argv[3] if len(sys.argv) > 3 else "TIU-7"
    main(jumlah, output, prefix)
