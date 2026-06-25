"""
generate_analogi.py
Tipe: Analogi — A:B = C:? (overlay/add shape).
Format platform: 1 SVG 1340x400 (A, B, C + separator : = ?)
"""

import csv, sys, random
from overlay_simple_gen import SHAPE_NAMES, SHAPE_BUILDERS

FIELDNAMES = [
    "kode","fraktal","topik","pertanyaan","pilihan_a","pilihan_b",
    "pilihan_c","pilihan_d","pilihan_e","kunci_jawaban","pembahasan",
    "pattern_atas","pattern_kanan","pattern_bawah","pattern_kiri",
    "difficulty","shape_type",
]

def _shape_elems(shapes, size):
    lines = []
    for s in shapes:
        b = SHAPE_BUILDERS.get(s)
        if b:
            for el in b(0, 0, size):
                lines.append(el)
    return "\n".join(lines)

def _frame_svg(shapes, label, x, y, size=385, obj_size=111):
    inner = _shape_elems(shapes, obj_size)
    return (
        f"<g transform=\"translate({x},{y})\">"
        f"<rect x=\"7\" y=\"7\" width=\"{size-14}\" height=\"{size-14}\" fill=\"none\" stroke=\"#888\" stroke-width=\"2\"/>"
        f"<g transform=\"translate({size/2:.1f}, {size/2-15:.1f})\">"
        f"{inner}</g>"
        f"<text x=\"{size/2:.1f}\" y=\"{size-4}\" font-size=\"14\" text-anchor=\"middle\" fill=\"#888\">{label}</text>"
        f"</g>"
    )

def _question_svg(A_shapes, B_shapes, C_shapes):
    frame_w = 385
    gap1 = 85  # A->B gap with separator
    gap2 = 85  # B->C gap with separator
    x0 = 0
    x1 = x0 + frame_w + gap1
    x2 = x1 + frame_w + gap2
    total_w = x2 + frame_w + 15

    parts = [
        f"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 {total_w} 400\" width=\"100%\" height=\"100%\">",
        _frame_svg(A_shapes, "A", x0, 0),
        _frame_svg(B_shapes, "B", x1, 0),
        _frame_svg(C_shapes, "C", x2, 0),
        f"<text x=\"{x0+frame_w+gap1/2:.1f}\" y=\"200\" font-size=\"36\" text-anchor=\"middle\" fill=\"#000\" font-weight=\"bold\" font-family=\"serif\">:</text>",
        f"<text x=\"{x1+frame_w+gap2/2:.1f}\" y=\"200\" font-size=\"36\" text-anchor=\"middle\" fill=\"#000\" font-weight=\"bold\" font-family=\"serif\">=</text>",
        f"<text x=\"{x2+frame_w-10:.1f}\" y=\"200\" font-size=\"36\" text-anchor=\"middle\" fill=\"#000\" font-weight=\"bold\" font-family=\"serif\">?</text>",
        "</svg>",
    ]
    return "\n".join(parts)

def _option_svg(shapes, vb=400):
    size = vb * 0.35
    parts = [
        f"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 {vb} {vb}\" width=\"100%\" height=\"100%\">",
        f"<rect x=\"7\" y=\"7\" width=\"{vb-14}\" height=\"{vb-14}\" fill=\"none\" stroke=\"#888\" stroke-width=\"2\"/>",
        f"<g transform=\"translate({vb/2:.1f}, {vb/2-15:.1f})\">",
        _shape_elems(shapes, size),
        "</g>",
        f"<text x=\"{vb/2:.1f}\" y=\"{vb-8}\" font-size=\"14\" text-anchor=\"middle\" fill=\"#888\">D?</text>",
        "</svg>",
    ]
    return "\n".join(parts)

def build_soal(kode, fraktal, seed):
    rng = random.Random(seed)
    all_shapes = list(SHAPE_NAMES)

    X, Y, Z = rng.sample(all_shapes, 3)
    A = [X]
    B = [X, Y]
    C = [Z]
    answer = [Z, Y]

    opts = [answer, [Z], [Y], [Z, rng.choice([s for s in all_shapes if s not in (Y, Z)])], [Z, Z]]
    rng.shuffle(opts)
    correct_idx = opts.index(answer)
    labels = ["a","b","c","d","e"]
    kunci = labels[correct_idx]

    opts_dict = {lbl: _option_svg(opts[i]) for i, lbl in enumerate(labels)}

    pertanyaan = "Perhatikan analogi figural berikut. A:B = C:? Tentukan pilihan yang tepat.\n" + \
                 _question_svg(A, B, C)

    pembahasan = f"Pola: A ke B ditambah shape {Y}. Maka C = {Z} ditambah {Y} = {Z}+{Y}. Jawaban: {kunci.upper()}."

    return {
        "kode": kode, "fraktal": fraktal,
        "topik": "Figural - Analogi (A:B = C:?)",
        "pertanyaan": pertanyaan,
        "pilihan_a": opts_dict["a"], "pilihan_b": opts_dict["b"],
        "pilihan_c": opts_dict["c"], "pilihan_d": opts_dict["d"],
        "pilihan_e": opts_dict["e"], "kunci_jawaban": kunci,
        "pembahasan": pembahasan,
        "pattern_atas": 0, "pattern_kanan": 0, "pattern_bawah": 0, "pattern_kiri": 0,
        "difficulty": "sedang", "shape_type": "analogi",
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
    print(f"{len(rows)} analogi -> {out}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("python generate_analogi.py <jumlah> <out.csv> [prefix] [seed]")
        sys.exit(1)
    s = int(sys.argv[4]) if len(sys.argv) > 4 else 77777
    main(int(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "TIU-9", s)
