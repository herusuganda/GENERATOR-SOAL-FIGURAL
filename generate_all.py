"""
generate_all.py
Menggabungkan 4 tipe soal jadi 1 file CSV.
8 overlay + 8 odd + 7 analogi + 7 pola_langkah = 30 soal
"""
import csv, sys, os

FIELDNAMES = [
    "kode","fraktal","topik","pertanyaan","pilihan_a","pilihan_b",
    "pilihan_c","pilihan_d","pilihan_e","kunci_jawaban","pembahasan",
    "pattern_atas","pattern_kanan","pattern_bawah","pattern_kiri",
    "difficulty","shape_type",
]

CONFIG = [
    ("Generate grid 3x3 overlay", "generate_grid_3x3_overlay.py", 8, "TIU-M", 11111),
    ("Generate odd one out",       "generate_odd_one_out.py",     8, "TIU-M", 22222),
    ("Generate analogi",           "generate_analogi.py",        7, "TIU-M", 33333),
    ("Generate pola 5 langkah",    "generate_pola_5_langkah.py", 7, "TIU-M", 44444),
]

def main(output_csv):
    all_rows = []
    kode_counter = 1

    for label, script, count, prefix, seed in CONFIG:
        tmp = f"_tmp_{script.replace('.py','')}.csv"
        ret = os.system(f'python {script} {count} {tmp} {prefix} {seed}')
        if ret != 0:
            print(f"ERROR: {label} gagal!")
            sys.exit(1)

        with open(tmp, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                old_kode = row['kode']
                new_kode = f"TIU-M{kode_counter:02d}"
                row['kode'] = new_kode
                row['fraktal'] = str(kode_counter)
                all_rows.append(row)
                kode_counter += 1

        os.remove(tmp)

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        w.writerows(all_rows)

    print(f"\nSelesai! {len(all_rows)} soal campuran -> {output_csv}")
    for r in all_rows:
        print(f"  {r['kode']} | {r['topik'][:35]:35s} | kunci={r['kunci_jawaban']}")

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "output_campuran.csv"
    main(out)
