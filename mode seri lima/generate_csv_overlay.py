"""
generate_csv_overlay.py
Generate banyak soal tipe "melengkapi gabungan objek" (meniru soal 14 SKD CPNS)
sekaligus, langsung ke CSV format siap-import.

Cara pakai:
    python3 generate_csv_overlay.py <jumlah_soal> <output.csv> [kode_prefix]

Contoh:
    python3 generate_csv_overlay.py 20 soal_overlay_batch1.csv TIU-401

Setiap soal otomatis pilih 3 pasangan objek berbeda (untuk 3 baris konteks),
salah satu baris jadi target ("?"), lalu generate 5 opsi (1 benar + 4 distractor
dengan mode kesalahan acak: wrong_partner, shifted, single, resized).
"""

import csv
import sys
import random

from overlay_gen import OBJEK_POOL, render_sel_dua_baris, render_gabungan
from overlay_soal_builder import build_overlay_soal, render_distractors, shuffle_5_options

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

ATAS_KEYS = [k for k, v in OBJEK_POOL.items() if v["kind"] == "atas"]
BAWAH_KEYS = [k for k, v in OBJEK_POOL.items() if v["kind"] == "bawah"]


def build_pertanyaan_svg_gabungan(rows, target_row_idx):
    """
    Gabungkan SVG dari 3 baris konteks (kolom 1 + kolom 2) jadi 1 field 'pertanyaan',
    dengan komentar <!-- ROWn_KOL1/KOL2 --> seperti format OPSI 1 sebelumnya.
    Baris target hanya tampilkan kolom 1 (kolom 2 dikosongkan, mewakili '?').
    """
    parts = [NARASI_SOAL]
    for i, row in enumerate(rows):
        svg_kol1 = render_sel_dua_baris(row["objek_atas"], row["objek_bawah"])
        parts.append(f"<!-- ROW{i+1}_KOL1 -->{svg_kol1}")
        if row["is_target"]:
            parts.append(f"<!-- ROW{i+1}_KOL2_TANYA -->(lihat pilihan jawaban)")
        else:
            svg_kol2 = render_gabungan(row["objek_atas"], row["objek_bawah"])
            parts.append(f"<!-- ROW{i+1}_KOL2 -->{svg_kol2}")
    return "\n".join(parts)


def build_row(kode, fraktal, seed):
    rng_target = random.Random(seed)
    target_row = rng_target.randint(0, 2)  # baris mana yang jadi soal (acak 0,1,2)

    soal = build_overlay_soal(seed=seed, target_row=target_row)
    pertanyaan = build_pertanyaan_svg_gabungan(soal["rows"], target_row)

    correct_svg = render_gabungan(*soal["kunci_pasangan"])
    rng_distractor = random.Random(seed + 1000)
    distractors = render_distractors(
        *soal["kunci_pasangan"], rng_distractor, ATAS_KEYS, BAWAH_KEYS, n=4
    )
    opsi, kunci = shuffle_5_options(correct_svg, distractors, seed=seed + 2000)

    objek_atas, objek_bawah = soal["kunci_pasangan"]
    pembahasan = (
        f"Pada setiap baris, gambar di kolom kedua merupakan hasil PENGGABUNGAN objek "
        f"bagian atas dan objek bagian bawah dari kolom pertama menjadi satu bentuk, "
        f"dengan garis-garis yang saling berhimpitan menyatu menjadi satu garis. "
        f"Pasangan objek yang benar untuk baris ini adalah kombinasi tertentu yang konsisten "
        f"dengan pola baris-baris lain. Opsi-opsi lain salah karena: pasangan objek tertukar "
        f"dengan objek yang bukan pasangannya, posisi salah satu objek bergeser dari tengah, "
        f"hanya menampilkan satu objek saja (tidak digabung), atau ukuran salah satu objek "
        f"tidak proporsional. Jawaban yang benar adalah opsi {kunci.upper()}."
    )

    row = {
        "kode": kode,
        "fraktal": fraktal,
        "topik": "Figural - Melengkapi Gabungan Objek",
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
        "difficulty": "sulit",
        "shape_type": "custom-symbol",
    }
    return row


def main(jumlah_soal, output_csv, kode_prefix="TIU-4"):
    rng = random.Random(54321)  # seed master

    rows = []
    for i in range(jumlah_soal):
        kode = f"{kode_prefix}{i+1:03d}"
        fraktal = str(400 + i + 1)
        seed = rng.randint(1, 10_000_000)
        row = build_row(kode, fraktal, seed)
        rows.append(row)

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Selesai. {len(rows)} soal berhasil di-generate -> {output_csv}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Pemakaian: python3 generate_csv_overlay.py <jumlah_soal> <output.csv> [kode_prefix]")
        sys.exit(1)
    jumlah = int(sys.argv[1])
    output = sys.argv[2]
    prefix = sys.argv[3] if len(sys.argv) > 3 else "TIU-4"
    main(jumlah, output, prefix)
