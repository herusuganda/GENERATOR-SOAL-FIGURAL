"""
analogy_transform.py
Menghasilkan soal analogi A:B=C:? secara otomatis dari satu set "layers" dasar,
dengan menerapkan SATU aturan transformasi yang konsisten antara A->B dan C->D.

Pendekatan:
1. Definisikan frame A (base layers) dan frame C (base layers berbeda, biasanya
   lebih sederhana/berbeda shape supaya soal terlihat "acak" tapi aturannya sama).
2. Pilih satu fungsi transformasi (rotate_all, mirror_horizontal, resize_one,
   remove_one, swap_fill, dst).
3. Terapkan transformasi yang SAMA ke A->B dan C->D.
4. B dan D yang asli dipakai sebagai "kunci" (jawaban benar D = pilihan benar).
5. Generate 4 pengganggu (distractor) dengan transformasi yang SEDIKIT salah
   (parameter berbeda, atau elemen yang salah ditransformasi).

Ini membuat soal valid secara logis: siapa pun yang menemukan aturan transformasi
dari A->B, bisa menerapkannya ke C->D dengan jawaban yang sama persis dengan kunci.
"""

import copy
import random
from composite_gen import generate_composite_svg


def deep_copy_layers(layers):
    return copy.deepcopy(layers)


# ---------------------------------------------------------------------------
# Transformasi dasar — semua menerima (layers, **params) -> layers baru
# ---------------------------------------------------------------------------

def rotate_all(layers, degrees=90, center=(0.5, 0.5)):
    """Rotasi seluruh komposisi (posisi + orientasi tiap shape) di sekitar titik pusat frame."""
    import math
    cx, cy = center
    rad = math.radians(degrees)
    new_layers = deep_copy_layers(layers)
    for l in new_layers:
        dx, dy = l["x"] - cx, l["y"] - cy
        l["x"] = cx + dx * math.cos(rad) - dy * math.sin(rad)
        l["y"] = cy + dx * math.sin(rad) + dy * math.cos(rad)
        l["rotation"] = l.get("rotation", 0) + degrees
    return new_layers


def mirror_horizontal(layers):
    """Cerminkan posisi secara horizontal (kiri<->kanan)."""
    new_layers = deep_copy_layers(layers)
    for l in new_layers:
        l["x"] = 1.0 - l["x"]
        if l["shape"] in ("triangle", "arrow"):
            l["rotation"] = -(l.get("rotation", 0))
    return new_layers


def mirror_vertical(layers):
    """Cerminkan posisi secara vertikal (atas<->bawah)."""
    new_layers = deep_copy_layers(layers)
    for l in new_layers:
        l["y"] = 1.0 - l["y"]
    return new_layers


def resize_layer(layers, index, factor=1.5):
    """Ubah ukuran salah satu layer (index ke berapa dalam list) dengan faktor kali."""
    new_layers = deep_copy_layers(layers)
    new_layers[index]["size"] = min(0.95, new_layers[index]["size"] * factor)
    return new_layers


def remove_layer(layers, index):
    """Hapus salah satu layer dari komposisi."""
    new_layers = deep_copy_layers(layers)
    del new_layers[index]
    return new_layers


def toggle_fill(layers, index):
    """Tukar filled<->outline pada salah satu layer."""
    new_layers = deep_copy_layers(layers)
    new_layers[index]["filled"] = not new_layers[index].get("filled", True)
    return new_layers


def swap_two_layers_fill(layers, idx_a, idx_b):
    """Tukar status filled antara dua layer (mensimulasikan 'swap warna')."""
    new_layers = deep_copy_layers(layers)
    fa = new_layers[idx_a].get("filled", True)
    fb = new_layers[idx_b].get("filled", True)
    new_layers[idx_a]["filled"] = fb
    new_layers[idx_b]["filled"] = fa
    return new_layers


TRANSFORM_REGISTRY = {
    "rotate_90": lambda layers: rotate_all(layers, 90),
    "rotate_180": lambda layers: rotate_all(layers, 180),
    "rotate_-90": lambda layers: rotate_all(layers, -90),
    "mirror_horizontal": mirror_horizontal,
    "mirror_vertical": mirror_vertical,
}


def apply_named_transform(layers, transform_name):
    fn = TRANSFORM_REGISTRY.get(transform_name)
    if fn is None:
        raise ValueError(f"Transformasi tidak dikenal: {transform_name}. Pilihan: {list(TRANSFORM_REGISTRY)}")
    return fn(layers)


def build_analogy_soal(frame_a, frame_c, transform_name, distractor_specs):
    """
    Bangun 1 soal lengkap A:B = C:D dari frame_a dan frame_c (layers awal),
    dengan SATU transform_name yang diterapkan konsisten ke A->B dan C->D.

    distractor_specs: list of dict, tiap dict menjelaskan CARA membuat 1 pengganggu
        yang SALAH dari frame_d_benar, misalnya:
        {"type": "wrong_rotation", "degrees": 45}
        {"type": "toggle_fill", "index": 0}
        {"type": "remove_layer", "index": 1}
        {"type": "resize_layer", "index": 2, "factor": 1.8}
    Panjang distractor_specs harus 4 (untuk membentuk total 5 opsi termasuk kunci).

    Return: dict siap pakai berisi frame_a, frame_b, frame_c, frame_d_benar,
            dan 4 distractor layers, plus posisi_kunci (acak, supaya tidak selalu di A).
    """
    frame_b = apply_named_transform(frame_a, transform_name)
    frame_d_benar = apply_named_transform(frame_c, transform_name)

    distractors = []
    for spec in distractor_specs:
        d = deep_copy_layers(frame_d_benar)
        t = spec["type"]
        if t == "wrong_rotation":
            d = rotate_all(frame_c, spec.get("degrees", 45))
        elif t == "toggle_fill":
            d = toggle_fill(d, spec["index"])
        elif t == "remove_layer":
            d = remove_layer(d, spec["index"])
        elif t == "resize_layer":
            d = resize_layer(d, spec["index"], spec.get("factor", 1.5))
        elif t == "mirror_instead":
            d = mirror_horizontal(frame_c)
        else:
            raise ValueError(f"distractor type tidak dikenal: {t}")
        distractors.append(d)

    all_options = [frame_d_benar] + distractors  # index 0 = kunci, sisanya distractor
    return {
        "frame_a": frame_a,
        "frame_b": frame_b,
        "frame_c": frame_c,
        "frame_d_benar": frame_d_benar,
        "options_raw": all_options,  # urutan asli sebelum diacak; index 0 = jawaban benar
    }


def shuffle_options(options_raw, seed=None):
    """
    Acak urutan 5 opsi, return (options_shuffled, kunci_huruf).
    options_raw[0] HARUS jawaban benar (konvensi dari build_analogy_soal).
    """
    rng = random.Random(seed)
    labels = ["a", "b", "c", "d", "e"]
    indices = list(range(5))
    rng.shuffle(indices)
    correct_original_index = 0
    kunci_huruf = labels[indices.index(correct_original_index)]
    shuffled = [options_raw[i] for i in indices]
    return shuffled, kunci_huruf


def render_frame(layers, label=None):
    """Render satu frame (layers) ke SVG string via composite_gen."""
    return generate_composite_svg(layers, label=label)


def render_combined_stimulus(frame_a, frame_b, frame_c, vb=400):
    """
    Render frame A, B, C dalam SATU SVG horizontal dengan pemisah : dan =.
    Format: A : B = C : ?
    """
    svg_a = generate_composite_svg(frame_a, viewbox=vb, frame=True, label="A")
    svg_b = generate_composite_svg(frame_b, viewbox=vb, frame=True, label="B")
    svg_c = generate_composite_svg(frame_c, viewbox=vb, frame=True, label="C")

    # Ekstrak isi <svg>...</svg> dari masing-masing
    def inner_svg(s):
        start = s.index(">") + 1
        end = s.rindex("</svg>")
        return s[start:end]

    gap = 20
    sep_w = 50
    w = vb
    total_w = w * 3 + gap * 2 + sep_w * 2
    h = vb

    # Posisi A, B, C
    ax = 0
    sep1_x = w + gap
    bx = w + gap + sep_w
    sep2_x = w * 2 + gap + sep_w
    cx = w * 2 + gap * 2 + sep_w * 2

    body = []
    # Embed frame A, B, C via <g transform="translate(...)"> wrapping inner content
    for svg, ox, label in [(svg_a, ax, "A"), (svg_b, bx, "B"), (svg_c, cx, "C")]:
        content = inner_svg(svg)
        body.append(f'<g transform="translate({ox},0)">{content}</g>')

    # Separator :
    sep_y = h // 2
    body.append(f'<text x="{sep1_x + sep_w//2}" y="{sep_y}" font-size="36" text-anchor="middle" fill="#000" font-weight="bold" font-family="serif">:</text>')
    body.append(f'<text x="{sep2_x + sep_w//2}" y="{sep_y}" font-size="36" text-anchor="middle" fill="#000" font-weight="bold" font-family="serif">=</text>')
    # Tanda tanya setelah C
    q_x = cx + w + 10
    body.append(f'<text x="{q_x}" y="{sep_y}" font-size="36" text-anchor="middle" fill="#000" font-weight="bold" font-family="serif">?</text>')

    inner = "\n".join(body)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {h}" width="100%" height="100%">\n'
        f'{inner}\n</svg>'
    )


def build_soal_json(kode, fraktal, frame_a, frame_c, transform_name,
                    distractor_specs, pembahasan, difficulty="sedang",
                    narasi=None, seed=None):
    """
    Build satu soal analogi A:B::C:? lengkap dengan SVG, siap dijadikan CSV row.

    Return dict with keys matching generate_analogy_csv.py fieldnames:
        kode, fraktal, topik, pertanyaan, pilihan_a-e, kunci_jawaban,
        pembahasan, difficulty, shape_type
    """
    result = build_analogy_soal(frame_a, frame_c, transform_name, distractor_specs)
    frame_b = result["frame_b"]
    frame_d_benar = result["frame_d_benar"]
    options_raw = result["options_raw"]

    options_shuffled, kunci = shuffle_options(options_raw, seed=seed)

    pertanyaan = (narasi or "Perhatikan analogi figural berikut. A : B = C : ? "
                  "Tentukan pilihan yang tepat untuk menggantikan tanda tanya.")
    combined_svg = render_combined_stimulus(frame_a, frame_b, frame_c)

    row = {
        "kode": kode,
        "fraktal": fraktal,
        "topik": "Figural - Analogi Komposisi",
        "pertanyaan": pertanyaan + "\n" + combined_svg,
        "pilihan_a": render_frame(options_shuffled[0], label="D?"),
        "pilihan_b": render_frame(options_shuffled[1], label="D?"),
        "pilihan_c": render_frame(options_shuffled[2], label="D?"),
        "pilihan_d": render_frame(options_shuffled[3], label="D?"),
        "pilihan_e": render_frame(options_shuffled[4], label="D?"),
        "kunci_jawaban": kunci,
        "pembahasan": pembahasan,
        "difficulty": difficulty,
        "shape_type": "composite-analogy",
    }
    return row
