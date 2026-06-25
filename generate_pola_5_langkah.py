"""
generate_pola_5_langkah.py
Tipe: Pola 5 Langkah — 5 kotak (K1, K2, K3, ?, K5), cari K4.
Format platform: 5 SVG terpisah (masing-masing 400x400), dashed border untuk ?.
Progression: tiap langkah ditambah 1 shape baru.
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

def _kotak_svg(shapes, label, is_question=False, fill_mode="none"):
    """
    fill_mode: "none" = white fill, "gray" = #B9B9B9 solid, "white" = #FFFFFF
    """
    if is_question:
        return (
            f"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 400 400\" width=\"100%\" height=\"100%\">"
            f"<rect x=\"20\" y=\"20\" width=\"360\" height=\"360\" fill=\"none\" stroke=\"#888\" stroke-width=\"3\" stroke-dasharray=\"8,8\"/>"
            f"<text x=\"200\" y=\"210\" font-size=\"72\" text-anchor=\"middle\" fill=\"#aaa\" font-weight=\"bold\">?</text>"
            f"</svg>"
        )

    size = 95  # shape size in the 360x360 cell
    parts = [
        f"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 400 400\" width=\"100%\" height=\"100%\">",
        f"<rect x=\"20\" y=\"20\" width=\"360\" height=\"360\" fill=\"none\" stroke=\"#222222\" stroke-width=\"3\"/>",
        f"<g transform=\"translate(200, 185)\">",
        _shape_elems(shapes, size),
        "</g>",
        f"<text x=\"200\" y=\"396\" font-size=\"14\" text-anchor=\"middle\" fill=\"#888\">{label}</text>",
        "</svg>",
    ]
    return "\n".join(parts)

def _option_svg(shapes, vb=400):
    size = vb * 0.35
    parts = [
        f"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 {vb} {vb}\" width=\"100%\" height=\"100%\">",
        f"<rect x=\"20\" y=\"20\" width=\"{vb-40}\" height=\"{vb-40}\" fill=\"none\" stroke=\"#222222\" stroke-width=\"3\"/>",
        f"<g transform=\"translate({vb/2:.1f}, {vb/2-15:.1f})\">",
        _shape_elems(shapes, size),
        "</g>",
        "</svg>",
    ]
    return "\n".join(parts)

def build_soal(kode, fraktal, seed):
    rng = random.Random(seed)
    all_shapes = list(SHAPE_NAMES)

    shapes = rng.sample(all_shapes, 5)
    A, B, C, D, E = shapes

    frames = [[A], [A, B], [A, B, C], [A, B, C, D], [A, B, C, D, E]]
    missing_idx = 3  # K4

    answer = frames[missing_idx]

    # Build pertanyaan: 5 separate SVGs
    labels = ["K1", "K2", "K3", "?", "K5"]
    svgs = []
    for i in range(5):
        if i == missing_idx:
            svgs.append(_kotak_svg([], "?", is_question=True))
        else:
            svgs.append(_kotak_svg(frames[i], labels[i]))
    pertanyaan = ("Perhatikan pola lima kotak figural berikut. Tentukan kotak yang tepat "
                  "untuk mengisi posisi kotak ke-4 yang kosong (bertanda ?).\n" +
                  "\n".join(svgs))

    # Distractors
    opts = [answer, frames[2], frames[4],
            [A, B, C, rng.choice([s for s in all_shapes if s not in (A, B, C, D, E)])],
            [A, B, C, E]]
    rng.shuffle(opts)
    correct_idx = opts.index(answer)
    labels_opt = ["a","b","c","d","e"]
    kunci = labels_opt[correct_idx]

    opts_dict = {lbl: _option_svg(opts[i]) for i, lbl in enumerate(labels_opt)}

    pembahasan = (
        f"Pola: tiap langkah ditambah 1 shape. "
        f"K1={A}, K2={A}+{B}, K3={A}+{B}+{C}, "
        f"K5={A}+{B}+{C}+{D}+{E}. "
        f"Maka K4={A}+{B}+{C}+{D}. Jawaban: {kunci.upper()}."
    )

    return {
        "kode": kode, "fraktal": fraktal,
        "topik": "Figural - Pola 5 Langkah",
        "pertanyaan": pertanyaan,
        "pilihan_a": opts_dict["a"], "pilihan_b": opts_dict["b"],
        "pilihan_c": opts_dict["c"], "pilihan_d": opts_dict["d"],
        "pilihan_e": opts_dict["e"], "kunci_jawaban": kunci,
        "pembahasan": pembahasan,
        "pattern_atas": 0, "pattern_kanan": 0, "pattern_bawah": 0, "pattern_kiri": 0,
        "difficulty": "sedang", "shape_type": "pola-5-langkah",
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
    print(f"{len(rows)} pola 5 langkah -> {out}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("python generate_pola_5_langkah.py <jumlah> <out.csv> [prefix] [seed]")
        sys.exit(1)
    s = int(sys.argv[4]) if len(sys.argv) > 4 else 77777
    main(int(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "TIU-9", s)
