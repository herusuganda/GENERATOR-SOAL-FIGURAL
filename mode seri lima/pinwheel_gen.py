"""
pinwheel_gen.py
Generator SVG untuk soal figural tipe "seri gambar bunga/pinwheel" (meniru soal CPNS TIU).

Konsep:
- Setiap gambar = bunga/pinwheel dengan 4 atau 6 kelopak
- Setiap kelopak bisa "hitam" (terisi) atau "putih" (outline saja)
- Seluruh bunga bisa dirotasi (0°, 45°, 90°, 135°, 180°, 225°, 270°, 315°)
- Pola seri ditentukan oleh:
  1. Perubahan rotasi per langkah (misal +45° setiap kolom)
  2. Perubahan pola fill kelopak (misal kelopak terisi bergeser searah jarum jam)
  3. Kombinasi keduanya

Setiap bunga direpresentasikan sebagai dict:
    {
        "n_petals": 4 atau 6,
        "rotation": 0-315 (kelipatan 45),
        "fills": [0,1,0,1,...] (0=putih, 1=hitam, panjang = n_petals)
    }
"""

import math

STROKE = "#000000"
STROKE_W = 2.0
FILL_BLACK = "#333333"
FILL_WHITE = "#FFFFFF"
BG_COLOR = "#FFFFFF"


def render_pinwheel_svg(config, viewbox=200):
    """
    Render satu bunga/pinwheel sebagai SVG.
    
    config: dict {
        "n_petals": int (4 atau 6),
        "rotation": float (derajat),  
        "fills": list of int (0=putih, 1=hitam), panjang = n_petals,
        "style": "teardrop" | "rounded" | "pointed" (bentuk kelopak),
    }
    """
    n = config.get("n_petals", 4)
    rotation = config.get("rotation", 0)
    fills = config.get("fills", [0] * n)
    style = config.get("style", "teardrop")
    
    cx, cy = viewbox / 2, viewbox / 2
    # Radius kelopak proporsional terhadap viewbox
    petal_len = viewbox * 0.32
    petal_width = viewbox * 0.12
    
    elems = []
    
    # Gambar lingkaran tengah kecil
    center_r = viewbox * 0.06
    elems.append(
        f'<circle cx="{cx}" cy="{cy}" r="{center_r}" '
        f'fill="{FILL_BLACK}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>'
    )
    
    # Gambar setiap kelopak
    angle_step = 360 / n
    for i in range(n):
        angle_deg = rotation + i * angle_step
        angle_rad = math.radians(angle_deg)
        fill_color = FILL_BLACK if fills[i] else FILL_WHITE
        
        petal_svg = _draw_petal(cx, cy, angle_rad, petal_len, petal_width, 
                                fill_color, style)
        elems.append(petal_svg)
    
    body = "\n".join(elems)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {viewbox} {viewbox}" '
        f'width="100%" height="100%">\n'
        f'<rect width="{viewbox}" height="{viewbox}" fill="{BG_COLOR}"/>\n'
        f'<rect x="1" y="1" width="{viewbox-2}" height="{viewbox-2}" fill="none" '
        f'stroke="#333" stroke-width="2"/>\n'
        f'{body}\n</svg>'
    )


def _draw_petal(cx, cy, angle_rad, length, width, fill, style="teardrop"):
    """Gambar satu kelopak bunga."""
    if style == "teardrop":
        return _petal_teardrop(cx, cy, angle_rad, length, width, fill)
    elif style == "rounded":
        return _petal_rounded(cx, cy, angle_rad, length, width, fill)
    elif style == "pointed":
        return _petal_pointed(cx, cy, angle_rad, length, width, fill)
    return _petal_teardrop(cx, cy, angle_rad, length, width, fill)


def _petal_teardrop(cx, cy, angle_rad, length, width, fill):
    """Kelopak bentuk tetesan air / daun - seperti baling-baling."""
    # Titik ujung kelopak
    tip_x = cx + length * math.cos(angle_rad)
    tip_y = cy + length * math.sin(angle_rad)
    
    # Vektor tegak lurus untuk lebar kelopak
    perp_x = -math.sin(angle_rad) * width
    perp_y = math.cos(angle_rad) * width
    
    # Control points untuk kurva bezier
    # Membuat bentuk kelopak yang membulat di sisi dan lancip di ujung
    mid_dist = length * 0.5
    mid_x = cx + mid_dist * math.cos(angle_rad)
    mid_y = cy + mid_dist * math.sin(angle_rad)
    
    # Path: dari pusat, melengkung ke kiri, ke ujung, melengkung ke kanan, kembali
    cp1_x = mid_x + perp_x * 1.5
    cp1_y = mid_y + perp_y * 1.5
    cp2_x = mid_x - perp_x * 1.5
    cp2_y = mid_y - perp_y * 1.5
    
    d = (
        f"M {cx} {cy} "
        f"Q {cp1_x} {cp1_y} {tip_x} {tip_y} "
        f"Q {cp2_x} {cp2_y} {cx} {cy} Z"
    )
    
    return (
        f'<path d="{d}" fill="{fill}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>'
    )


def _petal_rounded(cx, cy, angle_rad, length, width, fill):
    """Kelopak bentuk oval/bulat."""
    # Gunakan ellipse yang dirotasi
    petal_cx = cx + (length * 0.5) * math.cos(angle_rad)
    petal_cy = cy + (length * 0.5) * math.sin(angle_rad)
    rx = length * 0.45
    ry = width * 0.9
    rot_deg = math.degrees(angle_rad)
    
    return (
        f'<ellipse cx="{petal_cx}" cy="{petal_cy}" rx="{rx}" ry="{ry}" '
        f'transform="rotate({rot_deg} {petal_cx} {petal_cy})" '
        f'fill="{fill}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>'
    )


def _petal_pointed(cx, cy, angle_rad, length, width, fill):
    """Kelopak bentuk lancip/segitiga - seperti shuriken."""
    tip_x = cx + length * math.cos(angle_rad)
    tip_y = cy + length * math.sin(angle_rad)
    
    perp_x = -math.sin(angle_rad) * width
    perp_y = math.cos(angle_rad) * width
    
    # Titik-titik sisi di dekat pusat
    side_dist = length * 0.15
    side1_x = cx + side_dist * math.cos(angle_rad) + perp_x
    side1_y = cy + side_dist * math.sin(angle_rad) + perp_y
    side2_x = cx + side_dist * math.cos(angle_rad) - perp_x
    side2_y = cy + side_dist * math.sin(angle_rad) - perp_y
    
    pts = f"{cx},{cy} {side1_x},{side1_y} {tip_x},{tip_y} {side2_x},{side2_y}"
    
    return (
        f'<polygon points="{pts}" fill="{fill}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>'
    )


# ---------------------------------------------------------------------------
# POLA TRANSFORMASI SERI
# Setiap transformasi = fungsi yang mengambil config dan mengembalikan config baru
# ---------------------------------------------------------------------------

def rotate_cw(config, degrees=45):
    """Rotasi searah jarum jam."""
    new = dict(config)
    new["rotation"] = (config["rotation"] + degrees) % 360
    new["fills"] = list(config["fills"])
    return new


def rotate_ccw(config, degrees=45):
    """Rotasi berlawanan arah jarum jam."""
    return rotate_cw(config, -degrees % 360)


def shift_fills_cw(config, steps=1):
    """Geser pola fill kelopak searah jarum jam (circular shift)."""
    new = dict(config)
    n = len(config["fills"])
    fills = list(config["fills"])
    new["fills"] = [fills[(i - steps) % n] for i in range(n)]
    return new


def shift_fills_ccw(config, steps=1):
    """Geser pola fill kelopak berlawanan arah jarum jam."""
    return shift_fills_cw(config, -steps)


def invert_fills(config):
    """Balik semua fill: hitam jadi putih, putih jadi hitam."""
    new = dict(config)
    new["fills"] = [1 - f for f in config["fills"]]
    return new


def add_one_fill(config):
    """Tambah satu kelopak hitam (dari yang pertama putih)."""
    new = dict(config)
    fills = list(config["fills"])
    for i in range(len(fills)):
        if fills[i] == 0:
            fills[i] = 1
            break
    new["fills"] = fills
    return new


def remove_one_fill(config):
    """Kurangi satu kelopak hitam (dari yang terakhir hitam)."""
    new = dict(config)
    fills = list(config["fills"])
    for i in range(len(fills) - 1, -1, -1):
        if fills[i] == 1:
            fills[i] = 0
            break
    new["fills"] = fills
    return new


def toggle_alternate(config):
    """Toggle fill kelopak selang-seling (ganjil/genap)."""
    new = dict(config)
    fills = list(config["fills"])
    for i in range(0, len(fills), 2):
        fills[i] = 1 - fills[i]
    new["fills"] = fills
    return new


def compose_transforms(*transforms):
    """Gabungkan beberapa transformasi menjadi satu."""
    def combined(config):
        result = config
        for t in transforms:
            result = t(result)
        return result
    return combined


# ---------------------------------------------------------------------------
# PRESET KONFIGURASI AWAL
# ---------------------------------------------------------------------------

PRESET_CONFIGS = [
    # 4-petal configs
    {"n_petals": 4, "rotation": 0, "fills": [1, 0, 1, 0], "style": "teardrop"},
    {"n_petals": 4, "rotation": 0, "fills": [1, 1, 0, 0], "style": "teardrop"},
    {"n_petals": 4, "rotation": 45, "fills": [1, 0, 0, 0], "style": "teardrop"},
    {"n_petals": 4, "rotation": 0, "fills": [0, 1, 1, 0], "style": "teardrop"},
    {"n_petals": 4, "rotation": 0, "fills": [1, 1, 1, 0], "style": "teardrop"},
    {"n_petals": 4, "rotation": 0, "fills": [1, 0, 0, 1], "style": "pointed"},
    {"n_petals": 4, "rotation": 45, "fills": [0, 1, 0, 1], "style": "pointed"},
    {"n_petals": 4, "rotation": 0, "fills": [1, 1, 0, 0], "style": "pointed"},
    {"n_petals": 4, "rotation": 0, "fills": [0, 0, 1, 1], "style": "rounded"},
    {"n_petals": 4, "rotation": 45, "fills": [1, 0, 1, 0], "style": "rounded"},
    # 6-petal configs
    {"n_petals": 6, "rotation": 0, "fills": [1, 0, 1, 0, 1, 0], "style": "teardrop"},
    {"n_petals": 6, "rotation": 0, "fills": [1, 1, 0, 0, 1, 0], "style": "teardrop"},
    {"n_petals": 6, "rotation": 30, "fills": [1, 0, 0, 1, 0, 0], "style": "teardrop"},
    {"n_petals": 6, "rotation": 0, "fills": [1, 1, 1, 0, 0, 0], "style": "rounded"},
    {"n_petals": 6, "rotation": 0, "fills": [0, 1, 0, 1, 0, 1], "style": "pointed"},
]
