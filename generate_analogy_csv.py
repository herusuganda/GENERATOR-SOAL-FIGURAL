"""
generate_analogy_csv.py
Convert file JSON berisi soal analogi (A:B::C:? dengan layer komposit) menjadi CSV final
siap-import ke sistem tryout, format OPSI 1 (SVG inline di field pertanyaan/pilihan_a-e).

Cara pakai:
    python3 generate_analogy_csv.py soal_analogi.json soal_output.csv

Format input JSON:
[
  {
    "kode": "TIU-201",
    "fraktal": "201",
    "topik": "Figural - Analogi Komposisi",
    "narasi_soal": "...",
    "frame_a": [ {layers...} ],
    "frame_c": [ {layers...} ],
    "transform_name": "rotate_90",
    "distractor_specs": [
      {"type": "wrong_rotation", "degrees": 45},
      {"type": "toggle_fill", "index": 0},
      {"type": "remove_layer", "index": 1},
      {"type": "resize_layer", "index": 0, "factor": 1.8}
    ],
    "kunci_jawaban": null,  // akan diacak otomatis
    "pembahasan": "...",
    "difficulty": "sedang"
  }
]
"""

import json
import csv
import sys

FIELDNAMES = [
    "kode", "fraktal", "topik", "pertanyaan", "pilihan_a", "pilihan_b",
    "pilihan_c", "pilihan_d", "pilihan_e", "kunci_jawaban", "pembahasan",
    "pattern_atas", "pattern_kanan", "pattern_bawah", "pattern_kiri",
    "difficulty", "shape_type",
]

def build_row(soal):
    from analogy_transform import build_analogy_soal, shuffle_options, render_frame, render_combined_stimulus

    frame_a = soal["frame_a"]
    frame_c = soal["frame_c"]
    transform_name = soal["transform_name"]
    distractor_specs = soal["distractor_specs"]
    seed = soal.get("seed", None)

    result = build_analogy_soal(frame_a, frame_c, transform_name, distractor_specs)
    frame_b = result["frame_b"]

    # Build options: [benar, distractor1, distractor2, distractor3, distractor4]
    options_raw = result["options_raw"]
    options_shuffled, kunci = shuffle_options(options_raw, seed=seed)

    narasi = soal.get("narasi_soal",
        "Perhatikan analogi figural berikut. A : B = C : ? "
        "Tentukan pilihan yang tepat untuk menggantikan tanda tanya.")
    combined_svg = render_combined_stimulus(frame_a, frame_b, frame_c)

    row = {
        "kode": soal.get("kode", ""),
        "fraktal": soal.get("fraktal", ""),
        "topik": soal.get("topik", "Figural - Analogi Komposisi"),
        "pertanyaan": narasi + "\n" + combined_svg,
        "pilihan_a": render_frame(options_shuffled[0], label="D?"),
        "pilihan_b": render_frame(options_shuffled[1], label="D?"),
        "pilihan_c": render_frame(options_shuffled[2], label="D?"),
        "pilihan_d": render_frame(options_shuffled[3], label="D?"),
        "pilihan_e": render_frame(options_shuffled[4], label="D?"),
        "kunci_jawaban": kunci,
        "pembahasan": soal.get("pembahasan", ""),
        "pattern_atas": "",
        "pattern_kanan": "",
        "pattern_bawah": "",
        "pattern_kiri": "",
        "difficulty": soal.get("difficulty", "sedang"),
        "shape_type": "composite-analogy",
    }
    return row


def main(input_json, output_csv):
    with open(input_json, "r", encoding="utf-8") as f:
        soal_list = json.load(f)

    if not isinstance(soal_list, list):
        soal_list = [soal_list]

    rows = []
    skipped = 0
    for idx, soal in enumerate(soal_list, start=1):
        required = ["frame_a", "frame_c", "transform_name", "distractor_specs", "pembahasan"]
        missing = [r for r in required if r not in soal]
        if missing:
            print(f"[SOAL #{idx}] PERINGATAN: field missing: {missing}")
            skipped += 1
            continue
        if len(soal["distractor_specs"]) != 4:
            print(f"[SOAL #{idx}] PERINGATAN: distractor_specs harus 4, got {len(soal['distractor_specs'])}")
            skipped += 1
            continue
        try:
            row = build_row(soal)
            rows.append(row)
        except Exception as e:
            print(f"[SOAL #{idx}] GAGAL generate: {e}")
            skipped += 1

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nSelesai. {len(rows)} soal berhasil di-generate, {skipped} dilewati.")
    print(f"Output: {output_csv}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Pemakaian: python3 generate_analogy_csv.py <input.json> <output.csv>")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
