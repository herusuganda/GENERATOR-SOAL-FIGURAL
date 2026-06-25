import csv
import sys
import random

from clover_gen import generate_clover_svg
from clover_soal_builder import (
    build_clover_soal, render_full_grid_row, render_correct_answer,
    render_distractors, shuffle_5_options,
)

FIELDNAMES = [
    "kode", "fraktal", "topik", "pertanyaan", "pilihan_a", "pilihan_b",
    "pilihan_c", "pilihan_d", "pilihan_e", "kunci_jawaban", "pembahasan",
    "pattern_atas", "pattern_kanan", "pattern_bawah", "pattern_kiri",
    "difficulty", "shape_type",
]

NARASI_SOAL = (
    "Carilah dari lima pilihan jawaban di bawah ini untuk melengkapi setiap seri "
    "gambar yang diberikan!"
)


def _cell(content_svg, is_question=False):
    if is_question:
        svg = (
            f'<svg viewBox="0 0 120 120">'
            f'<text x="60" y="74" font-size="44" text-anchor="middle" fill="#aaa" font-weight="bold">?</text>'
            f'</svg>'
        )
    else:
        svg = content_svg
    return f'<div class="cell">{svg}</div>'


def _svgs_to_120(svg_str):
    """Ubah viewBox 200->120 dalam SVG."""
    return svg_str.replace('viewBox="0 0 200 200"', 'viewBox="0 0 120 120"')


def build_pertanyaan_html(rows):
    matriks = '<div class="matriks">\n'
    for i, row in enumerate(rows):
        kol1, kol2, kol3 = render_full_grid_row(row["posisi_panah"], row["is_target"])
        matriks += _cell(_svgs_to_120(kol1))
        if kol2 is None:
            matriks += _cell(None, is_question=True)
        else:
            matriks += _cell(_svgs_to_120(kol2))
        matriks += _cell(_svgs_to_120(kol3))
        matriks += '\n'
    matriks += '</div>'
    return NARASI_SOAL + '\n' + matriks


def _opsi_svg(svg_str):
    """Ubah viewBox 200->80 untuk opsi."""
    return svg_str.replace('viewBox="0 0 200 200"', 'viewBox="0 0 80 80"')


def build_opsi_html(opsi_dict):
    parts = ['<div class="opsi">']
    for lbl in ["a", "b", "c", "d", "e"]:
        svg = _opsi_svg(opsi_dict[lbl])
        parts.append(
            f'<div class="opsi-item">'
            f'<div class="box">{svg}</div>'
            f'<span class="label-opsi">{lbl.upper()}</span>'
            f'</div>'
        )
    parts.append('</div>')
    return " ".join(parts)


def build_row(kode, fraktal, seed):
    rng_target = random.Random(seed)
    target_row = rng_target.randint(0, 2)

    soal = build_clover_soal(seed=seed, target_row=target_row)

    posisi_benar = soal["rows"][target_row]["posisi_panah"]
    correct_svg = render_correct_answer(posisi_benar)
    rng_distractor = random.Random(seed + 1000)
    distractors = render_distractors(posisi_benar, rng_distractor, n=4)
    opsi, kunci = shuffle_5_options(correct_svg, distractors, seed=seed + 2000)

    pertanyaan = build_pertanyaan_html(soal["rows"]) + "\n" + build_opsi_html(opsi)

    pembahasan = (
        f"Pada setiap baris di dalam kotak terdapat HANYA SATU objek clover yang "
        f"memiliki tanda panah hitam, dan posisi panah tersebut berada pada kolom "
        f"ke-dua (tengah) dengan arah tertentu yang konsisten untuk baris itu. "
        f"Opsi-opsi lain salah karena: terdapat dua panah sekaligus (melanggar aturan "
        f"'hanya satu'), arah panah tidak sesuai dengan pola baris yang ditanyakan, "
        f"atau tidak ada panah sama sekali. Jawaban yang benar adalah opsi {kunci.upper()}."
    )

    row = {
        "kode": kode,
        "fraktal": fraktal,
        "topik": "Figural - Pola Clover dan Posisi Tanda",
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
        "shape_type": "custom-symbol",
    }
    return row


def main(jumlah_soal, output_csv, kode_prefix="TIU-6"):
    rng = random.Random(98765)

    rows = []
    for i in range(jumlah_soal):
        kode = f"{kode_prefix}{i+1:02d}"
        fraktal = str(600 + i + 1)
        seed = rng.randint(1, 10_000_000)
        row = build_row(kode, fraktal, seed)
        rows.append(row)

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Selesai. {len(rows)} soal clover berhasil di-generate -> {output_csv}")
    for r in rows:
        print(f"  {r['kode']} | kunci={r['kunci_jawaban']}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Pemakaian: python3 generate_csv_clover.py <jumlah_soal> <output.csv> [kode_prefix]")
        sys.exit(1)
    jumlah = int(sys.argv[1])
    output = sys.argv[2]
    prefix = sys.argv[3] if len(sys.argv) > 3 else "TIU-6"
    main(jumlah, output, prefix)
