"""
composite_gen.py
Generator SVG untuk soal figural tipe "analogi komposisi multi-shape bertumpuk"
(A:B = C:?) seperti contoh: lingkaran besar + lubang lingkaran + kotak kecil + segitiga kecil.

Berbeda dari svg_gen.py (grid 3x3 simbol sejenis), di sini SETIAP frame adalah
KOMPOSISI BEBAS dari beberapa "layer" shape dengan properti masing-masing:
    - shape: circle, square, triangle, diamond, arrow, crescent (bulan sabit/lengkungan)
    - position: (x, y) relatif dalam frame 0.0-1.0
    - size: relatif terhadap frame
    - rotation: derajat
    - filled: True (hitam solid) / False (outline saja)
    - z_order: urutan tumpuk (angka kecil = paling belakang)

Pemakaian:
    layers = [
        {"shape": "circle", "x": 0.35, "y": 0.55, "size": 0.55, "filled": True, "z": 0},
        {"shape": "circle", "x": 0.55, "y": 0.45, "size": 0.40, "filled": False, "z": 1},
        {"shape": "square", "x": 0.78, "y": 0.22, "size": 0.18, "rotation": 0, "filled": True, "z": 2},
        {"shape": "triangle", "x": 0.78, "y": 0.78, "size": 0.18, "rotation": 0, "filled": True, "z": 2},
    ]
    svg = generate_composite_svg(layers)
"""

import math

STROKE_COLOR = "#000000"
FILL_COLOR = "#1a1a1a"
EMPTY_FILL = "#FFFFFF"


def _rotate_point(px, py, cx, cy, deg):
    rad = math.radians(deg)
    dx, dy = px - cx, py - cy
    rx = dx * math.cos(rad) - dy * math.sin(rad)
    ry = dx * math.sin(rad) + dy * math.cos(rad)
    return cx + rx, cy + ry


def _shape_svg(shape, cx, cy, size, rotation, filled, opacity=1.0):
    fill = FILL_COLOR if filled else EMPTY_FILL
    extra = f' fill-opacity="{opacity}"' if opacity != 1.0 else ""

    if shape == "circle":
        r = size / 2
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"{extra}/>'

    elif shape == "square":
        half = size / 2
        corners = [(cx-half, cy-half), (cx+half, cy-half), (cx+half, cy+half), (cx-half, cy+half)]
        if rotation:
            corners = [_rotate_point(x, y, cx, cy, rotation) for x, y in corners]
        pts = " ".join(f"{x},{y}" for x, y in corners)
        return f'<polygon points="{pts}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"{extra}/>'

    elif shape == "triangle":
        h = size
        pts_raw = [(cx, cy-h/2), (cx+h/2, cy+h/2), (cx-h/2, cy+h/2)]
        if rotation:
            pts_raw = [_rotate_point(x, y, cx, cy, rotation) for x, y in pts_raw]
        pts = " ".join(f"{x},{y}" for x, y in pts_raw)
        return f'<polygon points="{pts}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"{extra}/>'

    elif shape == "diamond":
        h = size / 2
        pts_raw = [(cx, cy-h), (cx+h, cy), (cx, cy+h), (cx-h, cy)]
        if rotation:
            pts_raw = [_rotate_point(x, y, cx, cy, rotation) for x, y in pts_raw]
        pts = " ".join(f"{x},{y}" for x, y in pts_raw)
        return f'<polygon points="{pts}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"{extra}/>'

    elif shape == "arrow":
        w, h = size, size * 0.6
        pts_raw = [
            (cx-w/2, cy-h*0.3), (cx+w*0.1, cy-h*0.3), (cx+w*0.1, cy-h*0.6),
            (cx+w/2, cy), (cx+w*0.1, cy+h*0.6), (cx+w*0.1, cy+h*0.3), (cx-w/2, cy+h*0.3),
        ]
        if rotation:
            pts_raw = [_rotate_point(x, y, cx, cy, rotation) for x, y in pts_raw]
        pts = " ".join(f"{x},{y}" for x, y in pts_raw)
        return f'<polygon points="{pts}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"{extra}/>'

    elif shape == "crescent":
        # Bulan sabit: lingkaran besar dikurangi lingkaran kecil offset (pakai mask)
        r = size / 2
        offset = r * 0.5
        mask_id = f"crescent_mask_{int(cx*1000)}_{int(cy*1000)}"
        return (
            f'<mask id="{mask_id}">'
            f'<rect x="{cx-r-5}" y="{cy-r-5}" width="{(r+5)*2}" height="{(r+5)*2}" fill="white"/>'
            f'<circle cx="{cx+offset}" cy="{cy}" r="{r*0.85}" fill="black"/>'
            f'</mask>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2" mask="url(#{mask_id})"{extra}/>'
        )

    elif shape == "zigzag_arrow":
        # Bentuk panah/anak-panah bersudut banyak, mirip kilat/zigzag kecil (untuk soal padat-overlap)
        w, h = size, size
        pts_raw = [
            (cx-w*0.5, cy-h*0.1), (cx-w*0.1, cy-h*0.5), (cx-w*0.05, cy-h*0.15),
            (cx+w*0.5, cy-h*0.45), (cx+w*0.15, cy+h*0.05), (cx+w*0.45, cy+h*0.2),
            (cx-w*0.1, cy+h*0.5), (cx-w*0.05, cy+h*0.1),
        ]
        if rotation:
            pts_raw = [_rotate_point(x, y, cx, cy, rotation) for x, y in pts_raw]
        pts = " ".join(f"{x},{y}" for x, y in pts_raw)
        return f'<polygon points="{pts}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"{extra}/>'

    elif shape == "pentagon":
        pts_raw = []
        for i in range(5):
            angle = -math.pi/2 + i * 2*math.pi/5
            pts_raw.append((cx + (size/2)*math.cos(angle), cy + (size/2)*math.sin(angle)))
        if rotation:
            pts_raw = [_rotate_point(x, y, cx, cy, rotation) for x, y in pts_raw]
        pts = " ".join(f"{x},{y}" for x, y in pts_raw)
        return f'<polygon points="{pts}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"{extra}/>'

    elif shape == "star":
        pts_raw = []
        r_out, r_in = size/2, size*0.2
        for i in range(10):
            r = r_out if i % 2 == 0 else r_in
            angle = -math.pi/2 + i * math.pi/5
            pts_raw.append((cx + r*math.cos(angle), cy + r*math.sin(angle)))
        if rotation:
            pts_raw = [_rotate_point(x, y, cx, cy, rotation) for x, y in pts_raw]
        pts = " ".join(f"{x},{y}" for x, y in pts_raw)
        return f'<polygon points="{pts}" fill="{fill}" stroke="{STROKE_COLOR}" stroke-width="2"{extra}/>'

    raise ValueError(f"Unknown shape: {shape}")


def generate_composite_svg(layers, viewbox=400, frame=True, label=None):
    """
    layers: list of dict, tiap dict:
        {
          "shape": "circle"|"square"|"triangle"|"diamond"|"arrow"|"crescent"|"pentagon",
          "x": 0.0-1.0 (posisi relatif horizontal, 0=kiri, 1=kanan),
          "y": 0.0-1.0 (posisi relatif vertikal, 0=atas, 1=bawah),
          "size": 0.0-1.0 (ukuran relatif terhadap frame),
          "rotation": derajat (opsional, default 0),
          "filled": True/False (opsional, default True),
          "opacity": 0.0-1.0 (opsional, default 1.0),
          "z": angka urutan tumpuk (opsional; default = urutan dalam list)
        }
    """
    vb = viewbox
    margin = 15
    inner = vb - 2 * margin

    # Sort by z-order (stable: kalau z tidak ada, pakai urutan asli)
    indexed = list(enumerate(layers))
    indexed.sort(key=lambda pair: pair[1].get("z", pair[0]))

    elems = []
    if frame:
        elems.append(
            f'<rect x="{margin//2}" y="{margin//2}" width="{vb-margin}" height="{vb-margin}" '
            f'fill="none" stroke="#888" stroke-width="2"/>'
        )

    for _, layer in indexed:
        cx = margin + layer["x"] * inner
        cy = margin + layer["y"] * inner
        size = layer["size"] * inner
        rotation = layer.get("rotation", 0)
        filled = layer.get("filled", True)
        opacity = layer.get("opacity", 1.0)
        elems.append(_shape_svg(layer["shape"], cx, cy, size, rotation, filled, opacity))

    body = "\n".join(elems)
    title = (
        f'<text x="{vb/2}" y="{vb-4}" font-size="14" text-anchor="middle" fill="#888">{label}</text>'
        if label else ""
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb} {vb}" width="100%" height="100%">\n'
        f'{body}\n{title}\n</svg>'
    )
