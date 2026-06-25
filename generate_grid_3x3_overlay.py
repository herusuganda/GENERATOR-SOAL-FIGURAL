"""
generate_grid_3x3_overlay.py
Tipe soal: grid 3x3 figural dengan pola A+B->C per baris (operasi overlay/superimpose).
Dua cell dipilih acak dari baris 2-3 (kiri/kanan) sebagai ?.
Peserta memilih opsi pasangan gambar yang tepat.
Format output CSV: SVG inline seperti contoh expect.csv.
"""

import csv
import sys
import random
from overlay_simple_gen import SHAPE_NAMES, SHAPE_BUILDERS

FIELDNAMES = [
    "kode", "fraktal", "topik", "pertanyaan", "pilihan_a", "pilihan_b",
    "pilihan_c", "pilihan_d", "pilihan_e", "kunci_jawaban", "pembahasan",
    "pattern_atas", "pattern_kanan", "pattern_bawah", "pattern_kiri",
    "difficulty", "shape_type",
]

CELL = 266.6
HALF = CELL / 2
SZ = 800

CX = [HALF, SZ / 2, SZ - HALF]
CY = [HALF, SZ / 2, SZ - HALF]


def _shape_elems(shapes, size):
    lines = []
    for s in shapes:
        b = SHAPE_BUILDERS.get(s)
        if b:
            for el in b(0, 0, size):
                lines.append(el)
    return "\n".join(lines)


def _cell_svg(cx, cy, shapes, size, q_label=None):
    if q_label is not None:
        return (
            f"<g transform=\"translate({cx:.1f}, {cy:.1f})\">"
            f"<text x=\"0\" y=\"28\" font-size=\"96\" text-anchor=\"middle\" fill=\"#aaa\" font-weight=\"bold\">{q_label}</text>"
            f"</g>"
        )
    inner = _shape_elems(shapes, size)
    return f"<g transform=\"translate({cx:.1f}, {cy:.1f})\">\n{inner}\n</g>"


def _question_svg(rows_data):
    parts = [
        "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 800 800\" width=\"100%\" height=\"100%\">",
        "<rect x=\"0\" y=\"0\" width=\"800\" height=\"800\" fill=\"none\" stroke=\"#333\" stroke-width=\"2\"/>",
    ]
    for i in [1, 2]:
        y = i * CELL
        parts.append(f"<line x1=\"0\" y1=\"{y:.1f}\" x2=\"800\" y2=\"{y:.1f}\" stroke=\"#999\" stroke-width=\"1\" stroke-dasharray=\"4,3\"/>")
        x = i * CELL
        parts.append(f"<line x1=\"{x:.1f}\" y1=\"0\" x2=\"{x:.1f}\" y2=\"800\" stroke=\"#999\" stroke-width=\"1\" stroke-dasharray=\"4,3\"/>")

    size = CELL * 0.65
    for ri, (left, mid, right, lq, rq) in enumerate(rows_data):
        parts.append(_cell_svg(CX[0], CY[ri], left, size, lq))
        parts.append(_cell_svg(CX[1], CY[ri], mid, size, None))
        parts.append(_cell_svg(CX[2], CY[ri], right, size, rq))

    parts.append("</svg>")
    return "\n".join(parts)


def _option_svg(shapes_a, shapes_b, label_a, label_b, vb=400):
    size = vb * 0.3
    lx = vb * 0.25
    rx = vb * 0.75
    cy = vb * 0.45
    parts = [
        f"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 {vb} {vb}\" width=\"100%\" height=\"100%\">",
        f"<rect x=\"1\" y=\"1\" width=\"{vb-2}\" height=\"{vb-2}\" fill=\"none\" stroke=\"#333\" stroke-width=\"2\"/>",
        f"<line x1=\"{vb/2}\" y1=\"10\" x2=\"{vb/2}\" y2=\"{vb-20}\" stroke=\"#ccc\" stroke-width=\"1\" stroke-dasharray=\"3,2\"/>",
        f"<text x=\"{lx:.1f}\" y=\"{vb-8}\" font-size=\"11\" text-anchor=\"middle\" fill=\"#888\">{label_a}</text>",
        f"<text x=\"{rx:.1f}\" y=\"{vb-8}\" font-size=\"11\" text-anchor=\"middle\" fill=\"#888\">{label_b}</text>",
        f"<g transform=\"translate({lx:.1f}, {cy:.1f})\">",
        _shape_elems(shapes_a, size),
        "</g>",
        f"<g transform=\"translate({rx:.1f}, {cy:.1f})\">",
        _shape_elems(shapes_b, size),
        "</g>",
        "</svg>",
    ]
    return "\n".join(parts)


def _render_option(pair, pos_labels):
    """pair = (answer_for_first_?, answer_for_second_?)"""
    a_shapes, b_shapes = pair
    return _option_svg(a_shapes, b_shapes, pos_labels[0], pos_labels[1])


def build_option_shuffled(correct_pair, distractors, pos_labels, seed):
    rng = random.Random(seed)
    all_opts = [correct_pair] + distractors
    idxs = list(range(5))
    rng.shuffle(idxs)
    labels = ["a", "b", "c", "d", "e"]
    kunci = labels[idxs.index(0)]
    result = {}
    for j, i in enumerate(idxs):
        result[labels[j]] = _render_option(all_opts[i], pos_labels)
    return result, kunci


def _rand_other_shape(exclude, rng, all_shapes):
    return rng.choice([s for s in all_shapes if s != exclude])


def generate_distractors(correct_a, correct_b, used_shapes, rng, a_is_overlay=False, b_is_overlay=False):
    """correct_a, correct_b are lists of shape names.
    a_is_overlay: if True, correct_a is an overlay (2 shapes); if False, single shape."""
    all_shapes = list(SHAPE_NAMES)
    used = set(used_shapes)
    for s in correct_a:
        used.add(s)
    for s in correct_b:
        used.add(s)

    unused = [s for s in all_shapes if s not in used]
    if len(unused) < 2:
        unused = [s for s in all_shapes if s not in correct_a]
    if not unused:
        unused = all_shapes[:]

    dists = []
    seen = set()
    seen.add((tuple(correct_a), tuple(correct_b)))

    def rnd_single(exclude_set=None):
        pool = [s for s in all_shapes if exclude_set is None or s not in exclude_set]
        if not pool:
            pool = all_shapes
        return rng.choice(pool)

    def rnd_overlay(exclude_set=None):
        a = rnd_single(exclude_set)
        b = rnd_single({a} | (exclude_set or set()))
        if a == b:
            b = rnd_single({a})
        return [a, b]

    # Type 1: wrong A, correct B
    wrong_a = rnd_single(set(correct_a) if not a_is_overlay else set(correct_a))
    pair = ([wrong_a], correct_b)
    key = (tuple([wrong_a]), tuple(correct_b))
    if key not in seen:
        dists.append(pair)
        seen.add(key)

    # Type 2: correct A, wrong B
    wrong_b = rnd_overlay(set(correct_b) if b_is_overlay else set(correct_b))
    pair = (correct_a, wrong_b)
    key = (tuple(correct_a), tuple(wrong_b))
    if key not in seen:
        dists.append(pair)
        seen.add(key)

    # Type 3: both wrong
    while len(dists) < 4:
        wa = rnd_single()
        wb = rnd_overlay()
        pair = ([wa], wb)
        key = (tuple([wa]), tuple(wb))
        if key not in seen:
            dists.append(pair)
            seen.add(key)

    rng.shuffle(dists)
    return dists[:4]


def build_soal(kode, fraktal, seed):
    rng = random.Random(seed)

    shapes = rng.sample(SHAPE_NAMES, 6)
    A, B, C, D, E, F = shapes

    # Row 1: fully shown (example)
    row1 = ([A], [B], [A, B], None, None)

    # Randomly assign ?1, ?2 for rows 2 and 3 (left or right, never middle)
    q_counter = 1
    correct_pair = []
    rows_data = [row1]

    row_configs = [
        (1, C, D, [C, D]),  # (row_idx, left, mid, overlay_result)
        (2, E, F, [E, F]),
    ]

    for ri, left_s, mid_s, result_s in row_configs:
        if rng.random() < 0.5:
            # empty left: ? + mid = result => answer = left
            lq, rq = f"?{q_counter}", None
            left_shapes = []
            right_shapes = result_s
            answer = [left_s]
            correct_pair.append(answer)
            rows_data.append((left_shapes, [mid_s], right_shapes, lq, rq))
        else:
            # empty right: left + mid = ? => answer = overlay
            lq, rq = None, f"?{q_counter}"
            left_shapes = [left_s]
            right_shapes = []
            answer = result_s
            correct_pair.append(answer)
            rows_data.append((left_shapes, [mid_s], right_shapes, lq, rq))
        q_counter += 1

    used_shapes = [A, B, C, D, E, F]
    distractors = generate_distractors(
        correct_pair[0], correct_pair[1], used_shapes, rng,
        a_is_overlay=len(correct_pair[0]) > 1,
        b_is_overlay=len(correct_pair[1]) > 1,
    )

    opts, kunci = build_option_shuffled(correct_pair, distractors, ["1", "2"], seed + 999)

    pertanyaan = "Apa isian yang tepat untuk melengkapi pola ini ?\n" + _question_svg(rows_data)

    # Build pembahasan
    descs = []
    for ri, (left_s, mid_s, result_s) in enumerate([(A, B, [A, B]), (C, D, [C, D]), (E, F, [E, F])]):
        lbl = f"Baris {ri+1}"
        if ri == 0:
            descs.append(f"{lbl}: {left_s}+{mid_s}={result_s[0]}+{result_s[1]}")
        else:
            lq = rows_data[ri][3]
            rq = rows_data[ri][4]
            if lq:
                descs.append(f"{lbl}: {lq}+{mid_s}={result_s[0]}+{result_s[1]} jadi {lq}={left_s}")
            elif rq:
                descs.append(f"{lbl}: {left_s}+{mid_s}={rq} jadi {rq}={left_s}+{mid_s}")
            else:
                descs.append(f"{lbl}: {left_s}+{mid_s}={result_s[0]}+{result_s[1]}")

    pembahasan = "Pola: setiap baris, kiri + tengah digabung (overlay) = kanan. " + ", ".join(descs)

    row = {
        "kode": kode,
        "fraktal": fraktal,
        "topik": "Figural - Grid 3x3 Overlay (2 kosong) - Variasi",
        "pertanyaan": pertanyaan,
        "pilihan_a": opts["a"],
        "pilihan_b": opts["b"],
        "pilihan_c": opts["c"],
        "pilihan_d": opts["d"],
        "pilihan_e": opts["e"],
        "kunci_jawaban": kunci,
        "pembahasan": pembahasan,
        "pattern_atas": 0,
        "pattern_kanan": 0,
        "pattern_bawah": 0,
        "pattern_kiri": 0,
        "difficulty": "sedang",
        "shape_type": "overlay-grid-3x3",
    }
    return row


def main(jumlah_soal, output_csv, kode_prefix="TIU-9", global_seed=77777):
    rng = random.Random(global_seed)
    rows = []
    for i in range(jumlah_soal):
        kode = f"{kode_prefix}{i+1:02d}"
        fraktal = str(900 + i + 1)
        seed = rng.randint(1, 10_000_000)
        row = build_soal(kode, fraktal, seed)
        rows.append(row)

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Selesai. {len(rows)} soal grid 3x3 overlay -> {output_csv}")
    for r in rows:
        print(f"  {r['kode']} | kunci={r['kunci_jawaban']}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Pemakaian: python generate_grid_3x3_overlay.py <jumlah> <output.csv> [prefix] [seed]")
        sys.exit(1)
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 77777
    main(int(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "TIU-9", seed)
