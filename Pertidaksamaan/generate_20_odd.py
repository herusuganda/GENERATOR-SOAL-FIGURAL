"""
Generate 20 soal odd-one-out (TIU-301 s.d. TIU-320) JSON + CSV.
"""
import json, csv, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from composite_gen import generate_composite_svg
from odd_one_out import generate_odd_one_out_soal, shuffle_odd_options, RULE_REGISTRY
import random

NARASI = "Diantara lima pilihan gambar yang disajikan, carilah satu gambar yang TIDAK memiliki kesamaan pola dengan empat gambar lain!"

RULE_DESC = {
    "two_outline_plus_small_solid": (
        "Empat gambar terdiri dari dua bentuk garis (outline) besar yang saling tumpang tindih "
        "di bagian atas, ditambah satu bentuk kecil berwarna hitam solid. Gambar jawaban berbeda "
        "karena posisi bentuk solid dan outline-nya terbalik (bentuk solid di atas, bentuk outline di bawah)."
    ),
    "sharp_angular_overlap": (
        "Empat gambar tersusun dari bentuk-bentuk bersudut tajam (segitiga, wajik, atau panah) "
        "yang saling tumpang tindih. Gambar jawaban berbeda karena hanya terdiri dari bentuk "
        "lengkung (lingkaran) tanpa sudut tajam sama sekali."
    ),
    "dense_jagged_cluster": (
        "Empat gambar terdiri dari kumpulan bentuk bersudut banyak (seperti panah/kilat) yang "
        "saling tumpang tindih rapat, dengan satu bagian berwarna hitam solid. Gambar jawaban "
        "berbeda karena bentuk-bentuknya tersebar longgar (tidak tumpang tindih) dan semuanya "
        "hanya garis outline tanpa bagian solid."
    ),
}

DIFF = {"two_outline_plus_small_solid":"sedang","sharp_angular_overlap":"sedang","dense_jagged_cluster":"sulit"}

FIELDNAMES = ["kode","fraktal","topik","pertanyaan","pilihan_a","pilihan_b","pilihan_c","pilihan_d","pilihan_e","kunci_jawaban","pembahasan","pattern_atas","pattern_kanan","pattern_bawah","pattern_kiri","difficulty","shape_type"]

seeds = [30101,30202,30303,30404,30505,30606,30707,30808,30909,31010,
         31111,31212,31313,31414,31515,31616,31717,31818,31919,32020]

rows_csv = []
soals_json = []

for i in range(20):
    kode = f"TIU-{301+i:03d}"
    fraktal = str(301+i)
    rules = list(RULE_REGISTRY.keys())
    rule_name = rules[i % 3]
    seed = seeds[i]
    
    result = generate_odd_one_out_soal(rule_name, seed=seed)
    shuffled, kunci = shuffle_odd_options(result["options_raw"], seed=seed+1)
    svgs = [generate_composite_svg(layers) for layers in shuffled]
    
    pembahasan = RULE_DESC[rule_name] + f" Jawaban yang benar adalah opsi {kunci.upper()}."
    
    row = {
        "kode": kode, "fraktal": fraktal,
        "topik": "Figural - Cari Pola Berbeda (Odd One Out)",
        "pertanyaan": NARASI,
        "pilihan_a": svgs[0], "pilihan_b": svgs[1],
        "pilihan_c": svgs[2], "pilihan_d": svgs[3],
        "pilihan_e": svgs[4],
        "kunci_jawaban": kunci, "pembahasan": pembahasan,
        "pattern_atas": 0, "pattern_kanan": 0,
        "pattern_bawah": 0, "pattern_kiri": 0,
        "difficulty": DIFF[rule_name],
        "shape_type": "custom-symbol",
    }
    rows_csv.append(row)
    
    soals_json.append({
        "kode": kode, "fraktal": fraktal,
        "rule_name": rule_name, "seed": seed,
        "pembahasan": pembahasan,
        "difficulty": DIFF[rule_name],
    })

# Write CSV
csv_path = os.path.join(os.path.dirname(__file__) or ".", "output_odd_20.csv")
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=FIELDNAMES)
    w.writeheader()
    w.writerows(rows_csv)

# Write JSON (metadata only, since SVG is huge)
json_path = os.path.join(os.path.dirname(__file__) or ".", "soal_odd_20.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(soals_json, f, ensure_ascii=False, indent=2)

print(f"Generated {len(rows_csv)} odd-one-out soal -> {csv_path}")
print(f"  Metadata -> {json_path}")
for r in rows_csv:
    print(f"  {r['kode']} | kunci={r['kunci_jawaban']} | diff={r['difficulty']}")
