"""
overlay_soal_builder.py
Membangun soal lengkap tipe "melengkapi gabungan objek" (meniru soal 14 SKD CPNS):

Grid berisi 3 baris. Tiap baris punya kolom 1 (objek atas+bawah terpisah),
kolom 2 (TANYA, jawaban = hasil gabungan), kolom 3 (objek atas+bawah lain, sebagai
referensi visual tambahan -- di soal asli kolom 3 punya gabungan yang BERBEDA
pasangan objek, untuk variasi visual, namun kita sederhanakan: kolom 3 dianggap
HINT yang menunjukkan hasil gabungan dari pasangan objek BERBEDA, supaya peserta
paham KONSEP gabungan sebelum menjawab kolom 2).

Karena 1 baris = 1 pasangan objek unik, total butuh BANYAK objek dasar berbeda
untuk 3 baris x 2 (atas+bawah) = perlu pool objek yang cukup.
"""

import random
import copy

from overlay_gen import OBJEK_POOL, render_sel_dua_baris, render_gabungan


def pick_pairs(rng, n_pairs=3):
    """
    Pilih n_pairs pasangan (objek_atas, objek_bawah) berbeda-beda dari OBJEK_POOL,
    memastikan tidak ada pasangan yang identik dalam 1 soal.
    """
    atas_keys = [k for k, v in OBJEK_POOL.items() if v["kind"] == "atas"]
    bawah_keys = [k for k, v in OBJEK_POOL.items() if v["kind"] == "bawah"]

    pairs = []
    used = set()
    attempts = 0
    while len(pairs) < n_pairs and attempts < 100:
        attempts += 1
        a = rng.choice(atas_keys)
        b = rng.choice(bawah_keys)
        if (a, b) not in used:
            used.add((a, b))
            pairs.append((a, b))
    return pairs


def build_overlay_soal(seed=None, target_row=1):
    """
    Bangun 1 soal: 3 baris pasangan objek, baris ke-`target_row` (default baris ke-2,
    index 1) jadi soal yang harus dijawab (kolom 2 = ?), baris lain HANYA sebagai
    konteks (kolom 2 sudah terisi gabungan yang benar, sebagai contoh).

    Return dict:
        "rows": list of 3 dict {"objek_atas", "objek_bawah", "is_target": bool}
        "kunci_pasangan": (objek_atas, objek_bawah) milik baris target
    """
    rng = random.Random(seed)
    pairs = pick_pairs(rng, n_pairs=3)
    rows = []
    for i, (a, b) in enumerate(pairs):
        rows.append({"objek_atas": a, "objek_bawah": b, "is_target": (i == target_row)})
    return {"rows": rows, "kunci_pasangan": pairs[target_row]}


def render_distractors(objek_atas, objek_bawah, rng, all_objek_keys_atas, all_objek_keys_bawah, n=4, viewbox=200):
    """
    Generate n SVG distractor (salah) dari pasangan objek yang benar, dengan
    variasi mode acak (wrong_partner, shifted, single, resized) supaya tiap
    distractor punya alasan "salah" yang berbeda dan masuk akal.
    """
    modes_pool = ["wrong_partner", "shifted", "single", "resized"]
    rng.shuffle(modes_pool)
    distractors = []
    for i in range(n):
        mode = modes_pool[i % len(modes_pool)]
        kwargs = {}
        if mode == "wrong_partner":
            if rng.random() < 0.5:
                pengganti = rng.choice([k for k in all_objek_keys_bawah if k != objek_bawah])
                kwargs["pengganti_bawah"] = pengganti
            else:
                pengganti = rng.choice([k for k in all_objek_keys_atas if k != objek_atas])
                kwargs["pengganti_atas"] = pengganti
        svg = render_gabungan(objek_atas, objek_bawah, viewbox=viewbox, distractor_mode=mode, **kwargs)
        distractors.append(svg)
    return distractors


def shuffle_5_options(correct_svg, distractor_svgs, seed=None):
    """Acak posisi 1 jawaban benar + 4 distractor jadi 5 opsi a-e, return (dict_opsi, kunci)."""
    rng = random.Random(seed)
    all_svgs = [correct_svg] + distractor_svgs
    indices = list(range(5))
    rng.shuffle(indices)
    labels = ["a", "b", "c", "d", "e"]
    kunci = labels[indices.index(0)]
    shuffled = [all_svgs[i] for i in indices]
    opsi = {labels[i]: shuffled[i] for i in range(5)}
    return opsi, kunci
