"""
svg_gen.py
Generator SVG untuk soal figural tipe "kotak 3x3 simbol" (TIU/TKD pattern recognition).

Mendukung banyak jenis simbol (shape_type), tidak hanya hati/wajik/salib:
heart, diamond, square, triangle, circle, star, arrow, cross

Setiap kotak (frame) = 3 baris x 3 kolom simbol. Tiap simbol bisa terisi
(abu-abu) atau kosong (putih/outline). Skema warna bisa dikustom per baris.

Pemakaian dasar:
    from svg_gen import generate_box_svg
    pattern = {
        "row1": {"shape": "heart",   "cells": [0,0,0]},
        "row2": {"shape": "diamond", "cells": [0,0,0]},
        "row3": {"shape": "cross",   "cells": [1,1,1]},
    }
    svg = generate_box_svg(pattern)
"""

FILLED_COLOR = "#B9B9B9"
EMPTY_COLOR = "#FFFFFF"
STROKE_COLOR = "#222222"


# ---------------------------------------------------------------------------
# Path/point builders per shape_type. Semua menerima (cx, cy, s) -> string SVG.
# s = "size" acuan (kira-kira lebar/tinggi bounding box simbol).
# ---------------------------------------------------------------------------

def _heart(cx, cy, s):
    d = (
        f"M {cx} {cy+0.30*s} "
        f"C {cx-0.50*s} {cy-0.20*s}, {cx-0.50*s} {cy-0.55*s}, {cx-0.18*s} {cy-0.55*s} "
        f"C {cx-0.02*s} {cy-0.55*s}, {cx} {cy-0.40*s}, {cx} {cy-0.30*s} "
        f"C {cx} {cy-0.40*s}, {cx+0.02*s} {cy-0.55*s}, {cx+0.18*s} {cy-0.55*s} "
        f"C {cx+0.50*s} {cy-0.55*s}, {cx+0.50*s} {cy-0.20*s}, {cx} {cy+0.30*s} Z"
    )
    return ("path", d)

def _diamond(cx, cy, s):
    pts = f"{cx},{cy-0.42*s} {cx+0.42*s},{cy} {cx},{cy+0.42*s} {cx-0.42*s},{cy}"
    return ("polygon", pts)

def _cross(cx, cy, s):
    a, b = 0.16*s, 0.42*s
    d = (
        f"M {cx-a} {cy-b} L {cx+a} {cy-b} L {cx+a} {cy-a} L {cx+b} {cy-a} "
        f"L {cx+b} {cy+a} L {cx+a} {cy+a} L {cx+a} {cy+b} L {cx-a} {cy+b} "
        f"L {cx-a} {cy+a} L {cx-b} {cy+a} L {cx-b} {cy-a} L {cx-a} {cy-a} Z"
    )
    return ("path", d)

def _square(cx, cy, s):
    half = 0.38 * s
    return ("rect_xy", (cx-half, cy-half, half*2, half*2))

def _triangle(cx, cy, s):
    h = 0.42 * s
    pts = f"{cx},{cy-h} {cx+h*0.95},{cy+h*0.8} {cx-h*0.95},{cy+h*0.8}"
    return ("polygon", pts)

def _circle(cx, cy, s):
    return ("circle", (cx, cy, 0.40*s))

def _star(cx, cy, s):
    import math
    points = []
    r_out, r_in = 0.45*s, 0.18*s
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        angle = -math.pi/2 + i * math.pi/5
        points.append(f"{cx+r*math.cos(angle)},{cy+r*math.sin(angle)}")
    return ("polygon", " ".join(points))

def _arrow(cx, cy, s):
    # Arrow pointing right
    w, h = 0.45*s, 0.42*s
    d = (
        f"M {cx-w} {cy-h*0.35} L {cx+w*0.2} {cy-h*0.35} L {cx+w*0.2} {cy-h*0.65} "
        f"L {cx+w} {cy} L {cx+w*0.2} {cy+h*0.65} L {cx+w*0.2} {cy+h*0.35} "
        f"L {cx-w} {cy+h*0.35} Z"
    )
    return ("path", d)


SHAPE_BUILDERS = {
    "heart": _heart,
    "diamond": _diamond,
    "cross": _cross,
    "square": _square,
    "triangle": _triangle,
    "circle": _circle,
    "star": _star,
    "arrow": _arrow,
}


def render_symbol(shape, cx, cy, s, filled, fill_color=None, empty_color=None):
    fill = fill_color or FILLED_COLOR if filled else (empty_color or EMPTY_COLOR)
    builder = SHAPE_BUILDERS.get(shape)
    if builder is None:
        raise ValueError(f"Unknown shape_type: {shape}. Pilihan: {list(SHAPE_BUILDERS)}")
    kind, data = builder(cx, cy, s)
    if kind == "path":
        return f'<path d="{data}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"/>'
    elif kind == "polygon":
        return f'<polygon points="{data}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"/>'
    elif kind == "circle":
        cx_, cy_, r = data
        return f'<circle cx="{cx_}" cy="{cy_}" r="{r}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"/>'
    elif kind == "rect_xy":
        x, y, w, h = data
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2" rx="3"/>'
    raise ValueError(kind)


def generate_box_svg(pattern, viewbox=400, label=None, frame_shape="square"):
    """
    pattern: dict berisi N baris, tiap baris:
        { "row_key": {"shape": "<shape_type>", "cells": [0/1, 0/1, 0/1]} }
    Urutan baris = urutan insertion dict (Python 3.7+ preserve order).

    frame_shape: "square" (kotak biasa) atau "diamond" (frame belah ketupat,
                 seperti contoh sistem Anda yang pakai polygon luar).
    """
    vb = viewbox
    margin = 20
    frame_size = vb - 2 * margin
    rows = list(pattern.items())
    n_rows = len(rows)
    row_h = frame_size / n_rows

    elems = []

    if frame_shape == "diamond":
        cx, cy, r = vb/2, vb/2, frame_size/2
        elems.append(
            f'<polygon points="{cx},{cy-r} {cx+r},{cy} {cx},{cy+r} {cx-r},{cy}" '
            f'fill="none" stroke="{STROKE_COLOR}" stroke-width="2"/>'
        )
    else:
        elems.append(
            f'<rect x="{margin}" y="{margin}" width="{frame_size}" height="{frame_size}" '
            f'fill="none" stroke="{STROKE_COLOR}" stroke-width="3"/>'
        )

    for r_idx, (row_key, row_def) in enumerate(rows):
        shape = row_def["shape"]
        cells = row_def["cells"]
        fill_color = row_def.get("fill_color")
        empty_color = row_def.get("empty_color")
        row_cy = margin + row_h * r_idx + row_h / 2
        n_cols = len(cells)
        cell_w = frame_size / n_cols
        sym_size = min(row_h, cell_w) * 0.62
        for c_idx, val in enumerate(cells):
            cx = margin + cell_w * c_idx + cell_w / 2
            filled = bool(val)
            # Border kotak persegi untuk setiap sel
            cell_x = margin + cell_w * c_idx
            cell_y = margin + row_h * r_idx
            elems.append(f'<rect x="{cell_x}" y="{cell_y}" width="{cell_w}" height="{row_h}" fill="none" stroke="{STROKE_COLOR}" stroke-width="1.5"/>')
            elems.append(render_symbol(shape, cx, row_cy, sym_size, filled, fill_color, empty_color))

    svg_body = "\n".join(elems)
    title = (
        f'<text x="{vb/2}" y="{vb-4}" font-size="14" text-anchor="middle" fill="#888">{label}</text>'
        if label else ""
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb} {vb}" width="100%" height="100%">\n'
        f'{svg_body}\n{title}\n</svg>'
    )
