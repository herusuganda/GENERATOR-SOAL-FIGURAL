"""
odd_one_out.py
Generator soal figural tipe "cari 1 gambar yang TIDAK sekelompok dengan 4 gambar lain".

Konsep:
- Tentukan SATU "aturan struktural" yang harus dipenuhi oleh 4 gambar (the rule).
  Contoh aturan: "2 shape outline besar overlap di atas + shape solid kecil di bawah"
- Generate 4 variasi yang SEMUA mematuhi aturan itu (beda shape/posisi/rotasi tapi
  strukturnya sama) -> ini A,B,C,D (atau diacak ke posisi mana saja)
- Generate 1 variasi yang MELANGGAR aturan secara struktural (bukan cuma beda shape,
  tapi beda KOMPOSISI/jumlah elemen/urutan layer/proporsi solid vs outline) -> ini si ganjil

Pendekatan ini berbeda dari analogy_transform.py (yang fokus ke transformasi A->B).
Di sini fokusnya ke "kepatuhan pada pola struktural", bukan transformasi pasangan.
"""

import copy
import random

from composite_gen import generate_composite_svg  # reuse shape renderer yang sudah ada


SHAPE_POOL = ["circle", "square", "triangle", "diamond", "arrow", "crescent", "pentagon"]


def _rand_shape(rng, exclude=None):
    pool = [s for s in SHAPE_POOL if s != exclude] if exclude else SHAPE_POOL
    return rng.choice(pool)


# ---------------------------------------------------------------------------
# RULE TEMPLATES
# Setiap rule template adalah fungsi yang menghasilkan SATU komposisi (list layers)
# yang konsisten dengan "struktur" tertentu, dengan elemen acak (shape/posisi/rotasi
# bisa beda-beda) tapi STRUKTUR-nya tetap sama.
# ---------------------------------------------------------------------------

def rule_two_outline_overlap_plus_small_solid(rng, n_small=1):
    """
    Struktur: 2 shape OUTLINE besar overlap di area atas + n_small shape SOLID kecil di bawah/samping.
    (Meniru soal nomor 2: A,B,C,D)
    """
    big_shapes = rng.sample(SHAPE_POOL, 2)
    layers = []
    # 2 shape besar outline, overlap di area atas-tengah
    layers.append({
        "shape": big_shapes[0], "x": rng.uniform(0.32, 0.42), "y": rng.uniform(0.32, 0.42),
        "size": rng.uniform(0.50, 0.62), "rotation": rng.choice([0, 15, 30, 45]),
        "filled": False, "z": 0,
    })
    layers.append({
        "shape": big_shapes[1], "x": rng.uniform(0.52, 0.62), "y": rng.uniform(0.32, 0.42),
        "size": rng.uniform(0.48, 0.58), "rotation": rng.choice([0, 20, 40]),
        "filled": False, "z": 1,
    })
    # n_small shape solid kecil di bawah
    for i in range(n_small):
        small_shape = _rand_shape(rng)
        layers.append({
            "shape": small_shape, "x": rng.uniform(0.25, 0.75), "y": rng.uniform(0.72, 0.85),
            "size": rng.uniform(0.12, 0.20), "rotation": rng.choice([0, 90]),
            "filled": True, "z": 2 + i,
        })
    return layers


def rule_broken_structure_solid_top_outline_bottom(rng, n_top=2):
    """
    Struktur PELANGGAR untuk rule di atas: n_top shape SOLID di atas + shape OUTLINE
    overlap di bawah (posisi solid/outline TERTUKAR dari rule normal).
    (Meniru opsi E pada soal nomor 2)
    """
    layers = []
    for i in range(n_top):
        s = _rand_shape(rng)
        layers.append({
            "shape": s, "x": rng.uniform(0.30, 0.55) + i*0.1, "y": rng.uniform(0.15, 0.28),
            "size": rng.uniform(0.14, 0.20), "rotation": 0, "filled": True, "z": i,
        })
    big_shapes = rng.sample(SHAPE_POOL, 2)
    layers.append({
        "shape": big_shapes[0], "x": rng.uniform(0.35, 0.45), "y": rng.uniform(0.60, 0.72),
        "size": rng.uniform(0.40, 0.50), "rotation": 0, "filled": False, "z": 10,
    })
    layers.append({
        "shape": big_shapes[1], "x": rng.uniform(0.55, 0.65), "y": rng.uniform(0.60, 0.72),
        "size": rng.uniform(0.35, 0.45), "rotation": 0, "filled": False, "z": 11,
    })
    return layers


def rule_sharp_angular_overlap(rng):
    """
    Struktur: beberapa shape bersudut tajam (triangle/diamond/arrow) saling overlap
    membentuk komposisi runcing/bintang. (Meniru soal nomor 4: A,B,C,D)
    """
    angular_shapes = ["triangle", "diamond", "arrow"]
    n = rng.choice([2, 3])
    layers = []
    for i in range(n):
        s = rng.choice(angular_shapes)
        layers.append({
            "shape": s,
            "x": 0.5 + rng.uniform(-0.15, 0.15),
            "y": 0.5 + rng.uniform(-0.15, 0.15),
            "size": rng.uniform(0.45, 0.70),
            "rotation": rng.choice([0, 30, 45, 60, 90, 120, 160, 200]),
            "filled": False,
            "z": i,
        })
    return layers


def rule_smooth_no_sharp_angle(rng):
    """
    Struktur PELANGGAR untuk rule di atas: hanya shape lengkung (circle), tanpa sudut
    tajam sama sekali. (Meniru opsi E pada soal nomor 4: 2 lingkaran overlap)
    """
    layers = []
    layers.append({"shape": "circle", "x": 0.42, "y": 0.5, "size": 0.55, "filled": False, "z": 0})
    layers.append({"shape": "circle", "x": 0.60, "y": 0.5, "size": 0.45, "filled": rng.choice([True, False]), "z": 1})
    return layers


def rule_dense_jagged_cluster(rng, n_shapes=4, n_solid=1):
    """
    Struktur: 3-4 shape bersudut tajam/zigzag kecil, overlap RAPAT membentuk
    gerombolan padat, mayoritas outline + sedikit (biasanya 1) yang solid hitam.
    (Meniru soal nomor 3: A,B,C,D)
    """
    jagged_shapes = ["zigzag_arrow", "arrow", "triangle", "diamond"]
    layers = []
    # Posisi cluster di sekitar pusat, overlap rapat (radius kecil antar elemen)
    base_x, base_y = 0.5, 0.5
    solid_indices = rng.sample(range(n_shapes), k=min(n_solid, n_shapes))
    for i in range(n_shapes):
        s = rng.choice(jagged_shapes)
        offset_x = rng.uniform(-0.18, 0.18)
        offset_y = rng.uniform(-0.18, 0.18)
        layers.append({
            "shape": s,
            "x": base_x + offset_x,
            "y": base_y + offset_y,
            "size": rng.uniform(0.30, 0.45),
            "rotation": rng.choice([0, 30, 60, 90, 120, 150, 200, 250, 300]),
            "filled": i in solid_indices,
            "z": i,
        })
    return layers


def rule_sparse_loose_cluster(rng, n_shapes=3):
    """
    Struktur PELANGGAR untuk dense_jagged_cluster: shape yang sama jenisnya tapi
    TERSEBAR LONGGAR (tidak overlap rapat) dan SEMUA outline (tidak ada solid).
    Esensi pelanggaran: kepadatan overlap & proporsi solid:outline berbeda.
    """
    jagged_shapes = ["zigzag_arrow", "arrow", "triangle", "diamond"]
    layers = []
    positions = [(0.25, 0.3), (0.7, 0.25), (0.5, 0.7)]
    for i in range(n_shapes):
        s = rng.choice(jagged_shapes)
        x, y = positions[i % len(positions)]
        layers.append({
            "shape": s,
            "x": x + rng.uniform(-0.05, 0.05),
            "y": y + rng.uniform(-0.05, 0.05),
            "size": rng.uniform(0.22, 0.30),
            "rotation": rng.choice([0, 45, 90, 180]),
            "filled": False,  # semua outline, tidak ada yang solid -> pelanggaran proporsi
            "z": i,
        })
    return layers


RULE_REGISTRY = {
    "two_outline_plus_small_solid": rule_two_outline_overlap_plus_small_solid,
    "sharp_angular_overlap": rule_sharp_angular_overlap,
    "dense_jagged_cluster": rule_dense_jagged_cluster,
}

VIOLATION_REGISTRY = {
    "two_outline_plus_small_solid": rule_broken_structure_solid_top_outline_bottom,
    "sharp_angular_overlap": rule_smooth_no_sharp_angle,
    "dense_jagged_cluster": rule_sparse_loose_cluster,
}


def generate_odd_one_out_soal(rule_name, seed=None):
    """
    Generate 1 soal odd-one-out lengkap.
    Return dict: {
        "options_raw": [layers_x5],  # index 0-3 = patuh aturan, index 4 = ganjil/jawaban
        "rule_name": rule_name,
    }
    """
    rng = random.Random(seed)
    rule_fn = RULE_REGISTRY[rule_name]
    violation_fn = VIOLATION_REGISTRY[rule_name]

    conforming = [rule_fn(rng) for _ in range(4)]
    odd = violation_fn(rng)

    return {
        "options_raw": conforming + [odd],  # index 4 = jawaban (yang ganjil)
        "rule_name": rule_name,
    }


def shuffle_odd_options(options_raw, odd_index=4, seed=None):
    """Acak posisi 5 opsi, return (shuffled_list, kunci_huruf)."""
    rng = random.Random(seed)
    labels = ["a", "b", "c", "d", "e"]
    indices = list(range(5))
    rng.shuffle(indices)
    kunci_huruf = labels[indices.index(odd_index)]
    shuffled = [options_raw[i] for i in indices]
    return shuffled, kunci_huruf
