"""
generate_odd_one_out.py
Tipe: Odd One Out — 5 gambar overlay, 1 beda.
Format platform: teks pertanyaan + 5 opsi SVG (400x400).
"""

import csv, sys, random
from overlay_simple_gen import SHAPE_NAMES, SHAPE_BUILDERS

FIELDNAMES = [
    "kode","fraktal","topik","pertanyaan","pilihan_a","pilihan_b",
    "pilihan_c","pilihan_d","pilihan_e","kunci_jawaban","pembahasan",
    "pattern_atas","pattern_kanan","pattern_bawah","pattern_kiri",
    "difficulty","shape_type",
]

_Q_TEXT = "Diantara lima pilihan gambar yang disajikan, carilah satu gambar yang TIDAK memiliki kesamaan pola dengan empat gambar lain!"

def _shape_elems(shapes, size):
    lines = []
    for s in shapes:
        b = SHAPE_BUILDERS.get(s)
        if b:
            for el in b(0, 0, size):
                lines.append(el)
    return "\n".join(lines)

def _option_svg(shapes, vb=400):
    size = vb * 0.35
    parts = [
        f"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 {vb} {vb}\" width=\"100%\" height=\"100%\">",
        f"<rect x=\"7\" y=\"7\" width=\"{vb-14}\" height=\"{vb-14}\" fill=\"none\" stroke=\"#888\" stroke-width=\"2\"/>",
        f"<g transform=\"translate({vb/2:.1f}, {vb/2-15:.1f})\">",
        _shape_elems(shapes, size),
        "</g>",
        "</svg>",
    ]
    return "\n".join(parts)

def build_soal(kode, fraktal, seed):
    rng = random.Random(seed)
    all_shapes = list(SHAPE_NAMES)

    common = rng.choice(all_shapes)
    others = rng.sample([s for s in all_shapes if s != common], 4)
    normal = [[common, o] for o in others]
    spare = rng.sample([s for s in all_shapes if s != common], 2)
    odd = spare

    all_groups = normal + [odd]
    idxs = list(range(5))
    rng.shuffle(idxs)
    shuffled = [all_groups[i] for i in idxs]
    odd_idx = idxs.index(4)

    opts = {}
    for i, lbl in enumerate(["a","b","c","d","e"]):
        opts[lbl] = _option_svg(shuffled[i])

    kunci = ["a","b","c","d","e"][odd_idx]

    pembahasan = (
        f"4 gambar adalah overlay dari {common} dengan shape lain. "
        f"Gambar {chr(65+odd_idx)} ({shuffled[odd_idx][0]}+{shuffled[odd_idx][1]}) "
        f"tidak mengandung {common}."
    )

    return {
        "kode": kode, "fraktal": fraktal,
        "topik": "Figural - Cari Pola Berbeda (Odd One Out)",
        "pertanyaan": _Q_TEXT,
        "pilihan_a": opts["a"], "pilihan_b": opts["b"],
        "pilihan_c": opts["c"], "pilihan_d": opts["d"],
        "pilihan_e": opts["e"], "kunci_jawaban": kunci,
        "pembahasan": pembahasan,
        "pattern_atas": 0, "pattern_kanan": 0, "pattern_bawah": 0, "pattern_kiri": 0,
        "difficulty": "sedang", "shape_type": "odd-one-out",
    }

def main(jml, out, prefix="TIU-9", seed=77777):
    rng = random.Random(seed)
    rows = []
    for i in range(jml):
        kode = f"{prefix}{i+1:02d}"
        fraktal = str(900 + i + 1)
        s = rng.randint(1, 10_000_000)
        rows.append(build_soal(kode, fraktal, s))
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} odd one out -> {out}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("python generate_odd_one_out.py <jumlah> <out.csv> [prefix] [seed]")
        sys.exit(1)
    s = int(sys.argv[4]) if len(sys.argv) > 4 else 77777
    main(int(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "TIU-9", s)
