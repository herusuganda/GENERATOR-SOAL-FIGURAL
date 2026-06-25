"""
pinwheel_soal_builder.py
Membangun soal lengkap tipe "seri figural 3x3 bunga/pinwheel"
(meniru soal CPNS TIU yang ditunjukkan user).

Layout soal:
    Grid 3 baris × 3 kolom:
    [A1] [A2] [A3]
    [B1] [?]  [B3]
    [C1] [C2] [?]
    
    Dua sel bertanda "?" harus dijawab dari 5 pilihan.
    
Konsep:
- Setiap baris punya POLA TRANSFORMASI yang konsisten
  (misal: rotasi +90° per kolom, atau shift fill CW per kolom)
- Setiap kolom JUGA bisa punya pola
- Peserta harus menemukan pola dan mengisi sel yang kosong

Target soal: jawaban benar = sel yang sesuai pola

Karena ada 2 "?" tapi 5 pilihan, kita simplifikasi:
- Hanya SATU "?" yang ditanyakan (biasanya sel tengah atau pojok)
- Sel lain yang "?" hanya sebagai pengecoh visual

Alternatif (seperti soal asli): pertanyaan = "lengkapi setiap seri",
artinya peserta harus menemukan jawaban yang cocok untuk mengisi
SEMUA "?" sekaligus. Tapi untuk CSV kita pilih 1 target.
"""

import random
import copy
from pinwheel_gen import (
    render_pinwheel_svg, rotate_cw, rotate_ccw,
    shift_fills_cw, shift_fills_ccw, invert_fills,
    add_one_fill, remove_one_fill, compose_transforms,
    PRESET_CONFIGS,
)


# ---------------------------------------------------------------------------
# DEFINISI POLA SERI (row-wise transforms)
# Setiap pola = (transform_func, description)
# Transform diterapkan: col2 = transform(col1), col3 = transform(col2)
# ---------------------------------------------------------------------------

ROW_TRANSFORMS = [
    (lambda c: rotate_cw(c, 90), "Rotasi 90° searah jarum jam setiap langkah"),
    (lambda c: rotate_cw(c, 45), "Rotasi 45° searah jarum jam setiap langkah"),
    (lambda c: rotate_ccw(c, 90), "Rotasi 90° berlawanan arah jarum jam setiap langkah"),
    (lambda c: rotate_ccw(c, 45), "Rotasi 45° berlawanan arah jarum jam setiap langkah"),
    (lambda c: shift_fills_cw(c, 1), "Pola fill kelopak bergeser 1 posisi searah jarum jam"),
    (lambda c: shift_fills_ccw(c, 1), "Pola fill kelopak bergeser 1 posisi berlawanan arah jarum jam"),
    (lambda c: compose_transforms(
        lambda x: rotate_cw(x, 90),
        lambda x: shift_fills_cw(x, 1),
    )(c), "Rotasi 90° CW + shift fill 1 posisi CW setiap langkah"),
    (lambda c: compose_transforms(
        lambda x: rotate_cw(x, 45),
        lambda x: shift_fills_cw(x, 1),
    )(c), "Rotasi 45° CW + shift fill 1 posisi CW setiap langkah"),
    (lambda c: invert_fills(c), "Pola fill di-invert (hitam↔putih) setiap langkah"),
    (lambda c: compose_transforms(
        lambda x: rotate_cw(x, 90),
        lambda x: invert_fills(x),
    )(c), "Rotasi 90° CW + invert fill setiap langkah"),
]


def generate_row_series(start_config, transform_func, n_cols=3):
    """Generate seri 1 baris: [col1, col2, col3] berdasarkan transformasi."""
    series = [start_config]
    for _ in range(n_cols - 1):
        next_config = transform_func(series[-1])
        series.append(next_config)
    return series


def build_grid_3x3(seed=None):
    """
    Bangun grid 3×3 figural pinwheel.
    
    Setiap BARIS menggunakan transformasi yang SAMA.
    Baris-baris berbeda punya konfigurasi awal yang berbeda 
    tapi transformasi bersama (supaya kolom juga terlihat punya pola).
    
    Return:
        grid: list of 3 list (rows), each containing 3 config dicts
        transform_desc: deskripsi transformasi yang digunakan
        target_pos: (row, col) posisi sel yang ditanyakan
    """
    rng = random.Random(seed)
    
    # Pilih transformasi baris (sama untuk semua baris)
    transform_func, transform_desc = rng.choice(ROW_TRANSFORMS)
    
    # Pilih 3 konfigurasi awal yang berbeda tapi kompatibel
    # (jumlah kelopak sama, style bisa sama atau beda)
    n_petals = rng.choice([4, 6])
    style = rng.choice(["teardrop", "pointed", "rounded"])
    
    # Filter preset yang cocok
    compatible = [p for p in PRESET_CONFIGS if p["n_petals"] == n_petals]
    if len(compatible) < 3:
        # Jika kurang, generate random configs
        compatible = []
        for _ in range(3):
            fills = [rng.randint(0, 1) for _ in range(n_petals)]
            # Pastikan minimal ada 1 hitam dan 1 putih
            if all(f == 0 for f in fills):
                fills[0] = 1
            if all(f == 1 for f in fills):
                fills[0] = 0
            compatible.append({
                "n_petals": n_petals,
                "rotation": rng.choice([0, 45, 90, 135]) if n_petals == 4 else rng.choice([0, 30, 60, 90]),
                "fills": fills,
                "style": style,
            })
    
    # Pilih 3 konfigurasi awal berbeda
    rng.shuffle(compatible)
    start_configs = []
    for i in range(3):
        cfg = dict(compatible[i % len(compatible)])
        cfg["style"] = style
        # Variasi rotasi awal supaya baris berbeda
        if n_petals == 4:
            cfg["rotation"] = (cfg["rotation"] + i * rng.choice([0, 45, 90])) % 360
        else:
            cfg["rotation"] = (cfg["rotation"] + i * rng.choice([0, 30, 60])) % 360
        # Variasi fills supaya baris berbeda
        if i > 0:
            fills = list(cfg["fills"])
            shift = rng.randint(1, n_petals - 1)
            cfg["fills"] = [fills[(j + shift) % n_petals] for j in range(n_petals)]
        start_configs.append(cfg)
    
    # Generate grid
    grid = []
    for cfg in start_configs:
        row = generate_row_series(cfg, transform_func, n_cols=3)
        grid.append(row)
    
    # Pilih posisi target (sel yang ditanyakan)
    # Biasanya posisi (1,1) = tengah, atau (2,2) = pojok kanan bawah
    possible_targets = [(0, 2), (1, 1), (1, 2), (2, 1), (2, 2)]
    target_pos = rng.choice(possible_targets)
    
    return grid, transform_desc, target_pos


def render_grid_svg(grid, target_positions, cell_size=160, gap=8):
    """
    Render grid 3×3 sebagai HTML table dengan SVG di setiap sel.
    target_positions: list of (row, col) yang harus ditampilkan sebagai "?"
    """
    placeholder = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="100%" height="100%">'
        f'<rect x="10" y="10" width="180" height="180" fill="none" stroke="#888" '
        f'stroke-width="3" stroke-dasharray="8,8" rx="5"/>'
        f'<text x="100" y="115" font-size="64" text-anchor="middle" fill="#aaa" '
        f'font-weight="bold">?</text></svg>'
    )
    
    parts = ['<table border="1" cellpadding="4" cellspacing="0" '
             'style="border-collapse:collapse;margin:auto;border-color:#333">']
    
    for r in range(3):
        parts.append('<tr>')
        for c in range(3):
            if (r, c) in target_positions:
                svg = placeholder
            else:
                svg = render_pinwheel_svg(grid[r][c])
            parts.append(
                f'<td style="width:{cell_size}px;height:{cell_size}px;'
                f'padding:4px;text-align:center;vertical-align:middle">{svg}</td>'
            )
        parts.append('</tr>')
    
    parts.append('</table>')
    return "\n".join(parts)


def generate_distractors(correct_config, transform_func, rng, n=4):
    """
    Generate n distractor configs yang salah tapi mirip.
    Strategi:
    1. Rotasi salah (±45° atau ±90° dari jawaban benar)
    2. Fill terbalik
    3. Fill digeser
    4. Kombinasi rotasi + fill salah
    """
    distractors = []
    used = set()
    used.add(_config_key(correct_config))
    
    strategies = [
        # Rotasi salah
        lambda c: _modify_rotation(c, 45),
        lambda c: _modify_rotation(c, 90),
        lambda c: _modify_rotation(c, -45),
        lambda c: _modify_rotation(c, 180),
        # Fill digeser
        lambda c: shift_fills_cw(c, 1),
        lambda c: shift_fills_ccw(c, 1),
        # Fill inverted
        lambda c: invert_fills(c),
        # Rotasi + fill salah
        lambda c: shift_fills_cw(_modify_rotation(c, 90), 1),
        lambda c: invert_fills(_modify_rotation(c, 45)),
        lambda c: shift_fills_cw(_modify_rotation(c, -90), 1),
    ]
    
    rng.shuffle(strategies)
    
    for strat in strategies:
        if len(distractors) >= n:
            break
        dist = strat(correct_config)
        key = _config_key(dist)
        if key not in used:
            used.add(key)
            distractors.append(dist)
    
    # Jika masih kurang, buat random
    while len(distractors) < n:
        dist = dict(correct_config)
        dist["rotation"] = (correct_config["rotation"] + rng.choice([45, 90, 135, 180, 225, 270, 315])) % 360
        fills = list(correct_config["fills"])
        idx = rng.randint(0, len(fills) - 1)
        fills[idx] = 1 - fills[idx]
        dist["fills"] = fills
        key = _config_key(dist)
        if key not in used:
            used.add(key)
            distractors.append(dist)
    
    return distractors[:n]


def _modify_rotation(config, degrees):
    new = dict(config)
    new["rotation"] = (config["rotation"] + degrees) % 360
    new["fills"] = list(config["fills"])
    return new


def _config_key(config):
    return (config["n_petals"], config["rotation"] % 360, tuple(config["fills"]), config.get("style", "teardrop"))


def shuffle_options(correct_svg, correct_config, distractor_configs, seed=None):
    """
    Acak posisi 1 jawaban benar + 4 distractor jadi 5 opsi a-e.
    Return (dict_opsi_svg, kunci_huruf)
    """
    rng = random.Random(seed)
    
    all_configs = [correct_config] + distractor_configs
    all_svgs = [render_pinwheel_svg(c) for c in all_configs]
    
    indices = list(range(5))
    rng.shuffle(indices)
    
    labels = ["a", "b", "c", "d", "e"]
    kunci = labels[indices.index(0)]
    
    shuffled = [all_svgs[i] for i in indices]
    opsi = {labels[i]: shuffled[i] for i in range(5)}
    
    return opsi, kunci
