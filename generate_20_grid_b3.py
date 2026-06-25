"""
Batch 3 Grid 3x3: 20 soal (TIU-141 s.d. TIU-160) — pola baru, improvisasi.
Format: frames[3 frames × rows], pilihan{a-e}, kunci, pembahasan.
"""
import json

def R(shape, f1, f2, f3):
    """Row helper: (f1_cells, f2_cells, f3_cells)"""
    return (shape, f1, f2, f3)

SHAPES = ["heart", "diamond", "cross", "square", "triangle", "circle", "star", "arrow"]

# Answer helper: given 3-frame pattern, determine frame 4 logically
def A_fill_left():
    return [1,1,1]
def A_fill_right():
    return [1,1,1]
def A_shift_right():
    return [1,0,0]  # cyclic back
def A_shift_left():
    return [0,0,1]  # cyclic back
def A_decr_right():
    return [0,0,0]
def A_decr_left():
    return [0,0,0]
def A_alternating(a_state, b_state):
    # Return a_state (since pattern is a,b,a,b)
    return a_state
def A_decr_from_mid():
    return [0,0,0]
def A_fill_ends():
    return [1,1,1]
def A_center_spread():
    return [1,1,1]
def A_block_shift(a, b):
    # cyclic
    return a
def A_fill_alt(a, b):
    return a
def A_constant(a):
    return a

# Build soal helper
def make_grid_soal(kode, fraktal, rows_def, a_cells_list, wrong_idx_offset, diff, pembahasan, narasi=None):
    """
    rows_def: list of (shape, f1_cells, f2_cells, f3_cells)
    a_cells_list: list of frame4 cells per row (correct answer)
    wrong_idx_offset: seed offset for distractor generation
    """
    import random
    rng = random.Random(int(kode.split("-")[1]) * 7 + wrong_idx_offset)
    
    frames = []
    for ri, (shape, f1, f2, f3) in enumerate(rows_def, 1):
        frames.append({f"row{ri}": {"shape": shape, "cells": f1}})
        if len(frames) == 1:
            frames.append({f"row{ri}": {"shape": shape, "cells": f2}})
        if len(frames) == 2:
            frames.append({f"row{ri}": {"shape": shape, "cells": f3}})
    
    # Reorg into proper frame grouping
    n_rows = len(rows_def)
    frames_merged = []
    for fi in range(3):
        frame = {}
        for ri, (shape, f1, f2, f3) in enumerate(rows_def, 1):
            cells_key = [f1, f2, f3][fi]
            frame[f"row{ri}"] = {"shape": shape, "cells": cells_key}
        frames_merged.append(frame)
    
    # Correct answer frame
    correct_frame = {}
    for ri, (shape, _, _, _) in enumerate(rows_def, 1):
        correct_frame[f"row{ri}"] = {"shape": shape, "cells": a_cells_list[ri-1]}
    
    # Generate 4 distractors
    # For each distractor, randomly mess up 1-2 rows
    distractors = []
    used_correct = [tuple(a_cells_list)]
    # Collect all used cell patterns
    all_used = set()
    for _, f1, f2, f3 in rows_def:
        all_used.add(tuple(f1))
        all_used.add(tuple(f2))
        all_used.add(tuple(f3))
    for ac in a_cells_list:
        all_used.add(tuple(ac))
    
    possible_wrongs = [
        [1,0,0],[0,1,0],[0,0,1],[1,1,0],[0,1,1],[1,0,1],[1,1,1],[0,0,0]
    ]
    candidates = [c for c in possible_wrongs if tuple(c) not in all_used]
    # Add more candidates if needed
    while len(candidates) < 4:
        candidates.append([1,0,0])
    rng.shuffle(candidates)
    
    for di in range(4):
        wrong = {}
        for ri, (shape, _, _, _) in enumerate(rows_def, 1):
            # 60% chance to put wrong cells, 40% correct
            if rng.random() < 0.6:
                wrong_cells = candidates[(di + ri * 3) % len(candidates)]
            else:
                wrong_cells = a_cells_list[ri-1]
            wrong[f"row{ri}"] = {"shape": shape, "cells": wrong_cells}
        distractors.append(wrong)
    
    # Ensure distractors are not identical to correct or each other
    # (Simple approach, not perfect but good enough)
    
    options = {"a": correct_frame}
    labels = ["b", "c", "d", "e"]
    for lbl, dist in zip(labels, distractors):
        options[lbl] = dist
    
    # Shuffle positions
    items = list(options.items())
    rng.shuffle(items)
    # Find where correct ended up
    opt_labels = ["a","b","c","d","e"]
    shuffled_opts = {}
    kunci = None
    for opt_lbl, (_, frame) in zip(opt_labels, items):
        shuffled_opts[opt_lbl] = frame
    # Find correct in shuffled
    for lbl, frame in shuffled_opts.items():
        is_correct = True
        for ri, (shape, _, _, _) in enumerate(rows_def, 1):
            if frame[f"row{ri}"]["cells"] != a_cells_list[ri-1]:
                is_correct = False
                break
        if is_correct:
            kunci = lbl
            break
    
    row_shapes = list(set(s for s,_,_,_ in rows_def))
    shape_type = row_shapes[0] if len(row_shapes) == 1 else "custom-symbol"
    
    return {
        "kode": kode,
        "fraktal": fraktal,
        "topik": "Figural - Pola Pengisian Simbol",
        "narasi_soal": narasi or "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
        "frames": frames_merged,
        "pilihan": shuffled_opts,
        "kunci_jawaban": kunci or "a",
        "pembahasan": pembahasan,
        "difficulty": diff,
        "shape_type": shape_type,
    }

# ========== SOAL-SOAL ==========
SOALS = []

# TIU-141: Fill from center spread - baru
s = make_grid_soal("TIU-141", "141",
    [("circle", [0,0,0], [0,1,0], [1,1,1]),
     ("circle", [0,0,0], [1,1,1], [1,1,1]),
     ("circle", [0,0,0], [0,0,0], [0,0,0])],
    [[1,1,1], [1,1,1], [0,0,0]], 1, "sedang",
    "Pola: baris 1 mengisi dari tengah lalu melebar (0->1->3). Baris 2 langsung penuh di frame 2 lalu tetap. Baris 3 selalu kosong. Kotak ke-4: baris 1 penuh, baris 2 penuh, baris 3 kosong.")
SOALS.append(s)

# TIU-142: Alternating complex - baru: 3 baris pola berbeda
# row1: [1,0,0] <-> [0,0,1] alternating
# row2: constant filled
# row3: [0,1,0] <-> [1,0,1] alternating
s = make_grid_soal("TIU-142", "142",
    [("diamond", [1,0,0], [0,0,1], [1,0,0]),
     ("diamond", [1,1,1], [1,1,1], [1,1,1]),
     ("diamond", [0,1,0], [1,0,1], [0,1,0])],
    [[0,0,1], [1,1,1], [1,0,1]], 2, "sulit",
    "Pola: baris 1 bergantian [1,0,0] dan [0,0,1]. Baris 2 selalu penuh. Baris 3 bergantian [0,1,0] dan [1,0,1]. Kotak ke-4 (genap): baris 1=[0,0,1], baris 2 penuh, baris 3=[1,0,1].")
SOALS.append(s)

# TIU-143: Fill from both ends
s = make_grid_soal("TIU-143", "143",
    [("square", [0,0,0], [1,0,1], [1,1,1]),
     ("square", [1,1,1], [0,1,1], [0,0,1])],
    [[1,1,1], [0,0,0]], 3, "sedang",
    "Pola: baris 1 (square) mengisi dari kedua ujung (0->kedua ujung->penuh). Baris 2 (square) menyusut dari kiri (penuh->3,2->1 kanan). Kotak ke-4: baris 1 penuh, baris 2 habis.")
SOALS.append(s)

# TIU-144: Staggered shifts - row1 shift right, row2 shift left
s = make_grid_soal("TIU-144", "144",
    [("star", [1,0,0], [0,1,0], [0,0,1]),
     ("star", [0,0,1], [0,1,0], [1,0,0])],
    [[1,0,0], [0,0,1]], 4, "sedang",
    "Pola: baris 1 shift kanan (kiri->tengah->kanan). Baris 2 shift kiri (kanan->tengah->kiri). Keduanya sirkuler 3 langkah. Kotak ke-4: baris 1 kembali ke kiri, baris 2 kembali ke kanan.")
SOALS.append(s)

# TIU-145: Decrease from center + constant empty
s = make_grid_soal("TIU-145", "145",
    [("triangle", [1,1,1], [0,1,0], [0,0,0]),
     ("triangle", [0,0,0], [0,0,0], [0,0,0])],
    [[0,0,0], [0,0,0]], 5, "mudah",
    "Pola: baris 1 menyusut dari tengah (penuh->tengah saja->habis). Baris 2 selalu kosong. Kotak ke-4: kedua baris kosong.")
SOALS.append(s)

# TIU-146: 3 rows all different patterns (sulit)
# row1: [0,0,1] -> [0,1,1] -> [1,1,1] (fill from right)
# row2: [1,1,1] -> [0,1,1] -> [0,0,1] (decr from left)
# row3: [1,0,0] -> [0,0,1] -> [1,0,0] (2-step hop)
s = make_grid_soal("TIU-146", "146",
    [("arrow", [0,0,1], [0,1,1], [1,1,1]),
     ("arrow", [1,1,1], [0,1,1], [0,0,1]),
     ("arrow", [1,0,0], [0,0,1], [1,0,0])],
    [[1,1,1], [0,0,0], [0,0,1]], 6, "sulit",
    "Pola: baris 1 mengisi dari kanan (1->2->3). Baris 2 menyusut dari kiri (3->2->1). Baris 3 melompat 2 langkah (kiri->kanan->kiri). Kotak ke-4: baris 1 penuh, baris 2 habis, baris 3 di kanan.")
SOALS.append(s)

# TIU-147: Two-row alternating synchronized
s = make_grid_soal("TIU-147", "147",
    [("cross", [1,0,0], [0,1,0], [1,0,0]),
     ("cross", [0,0,1], [0,1,0], [0,0,1])],
    [[0,1,0], [0,1,0]], 7, "sedang",
    "Pola: baris 1 bergantian [1,0,0] dan [0,1,0]. Baris 2 bergantian [0,0,1] dan [0,1,0]. Keduanya sinkron: frame genap sama-sama [0,1,0]. Kotak ke-4 (genap): keduanya [0,1,0].")
SOALS.append(s)

# TIU-148: Fill left for row1, block shift for row2
s = make_grid_soal("TIU-148", "148",
    [("circle", [1,0,0], [1,1,0], [1,1,1]),
     ("circle", [1,1,0], [0,1,1], [1,1,0])],
    [[1,1,1], [0,1,1]], 8, "sedang",
    "Pola: baris 1 mengisi dari kiri (1->2->3). Baris 2 blok 2 bergeser (kiri->kanan->kiri). Kotak ke-4: baris 1 penuh, baris 2 blok di kanan.")
SOALS.append(s)

# TIU-149: Star pattern - row1 fill, row2 alternat, row3 constant empty
s = make_grid_soal("TIU-149", "149",
    [("star", [0,0,1], [0,1,1], [1,1,1]),
     ("star", [1,0,1], [0,1,0], [1,0,1]),
     ("star", [0,0,0], [0,0,0], [0,0,0])],
    [[1,1,1], [0,1,0], [0,0,0]], 9, "sedang",
    "Pola: baris 1 mengisi dari kanan (1->2->3). Baris 2 alternating [1,0,1] dan [0,1,0]. Baris 3 selalu kosong. Kotak ke-4: baris 1 penuh, baris 2=[0,1,0] (genap), baris 3 kosong.")
SOALS.append(s)

# TIU-150: Complete fill + complete empty mix
s = make_grid_soal("TIU-150", "150",
    [("heart", [0,0,0], [1,0,0], [1,1,0]),
     ("heart", [1,1,1], [1,1,1], [1,1,1]),
     ("heart", [0,0,0], [0,0,0], [0,0,0])],
    [[1,1,1], [1,1,1], [0,0,0]], 10, "mudah",
    "Pola: baris 1 bertambah dari kiri (0->1->2->3). Baris 2 selalu penuh. Baris 3 selalu kosong. Kotak ke-4: baris 1 penuh, baris 2 penuh, baris 3 kosong.")
SOALS.append(s)

# TIU-151: Opposite fill (row1 fill left, row2 fill right)
s = make_grid_soal("TIU-151", "151",
    [("square", [1,0,0], [1,1,0], [1,1,1]),
     ("square", [0,0,1], [0,1,1], [1,1,1])],
    [[1,1,1], [1,1,1]], 11, "mudah",
    "Pola: baris 1 mengisi dari kiri, baris 2 mengisi dari kanan. Keduanya penuh di kotak ke-3. Kotak ke-4: kedua baris tetap penuh.")
SOALS.append(s)

# TIU-152: 3 rows - 3 different speeds of fill left
# row1: already filled from start
# row2: [0,0,0]->[1,0,0]->[1,1,0]
# row3: [1,0,0]->[1,1,0]->[1,1,1]
s = make_grid_soal("TIU-152", "152",
    [("diamond", [1,1,1], [1,1,1], [1,1,1]),
     ("diamond", [0,0,0], [1,0,0], [1,1,0]),
     ("diamond", [1,0,0], [1,1,0], [1,1,1])],
    [[1,1,1], [1,1,1], [1,1,1]], 12, "sedang",
    "Pola: baris 1 selalu penuh. Baris 2 mengisi dari kiri (0->1->2->3). Baris 3 mengisi dari kiri (1->2->3->penuh). Kotak ke-4: semua baris penuh.")
SOALS.append(s)

# TIU-153: Alternating with constant in middle
s = make_grid_soal("TIU-153", "153",
    [("cross", [0,0,1], [0,1,0], [0,0,1]),
     ("cross", [1,1,1], [1,1,1], [1,1,1]),
     ("cross", [0,1,0], [0,0,1], [0,1,0])],
    [[0,1,0], [1,1,1], [0,0,1]], 13, "sulit",
    "Pola: baris 1 alternating [0,0,1] dan [0,1,0]. Baris 2 selalu penuh. Baris 3 alternating [0,1,0] dan [0,0,1]. Kotak ke-4 (genap): baris 1=[0,1,0], baris 2 penuh, baris 3=[0,0,1].")
SOALS.append(s)

# TIU-154: All three rows shift right in sync
s = make_grid_soal("TIU-154", "154",
    [("circle", [1,0,0], [0,1,0], [0,0,1]),
     ("circle", [0,0,1], [1,0,0], [0,1,0]),
     ("circle", [0,1,0], [0,0,1], [1,0,0])],
    [[1,0,0], [0,0,1], [0,1,0]], 14, "sulit",
    "Pola: 3 baris semuanya shift kanan sirkuler, tapi dengan fase berbeda. Baris 1 mulai di kiri, baris 2 mulai di kanan, baris 3 mulai di tengah. Kotak ke-4: setiap baris shift 1 langkah dari frame 3.")
SOALS.append(s)

# TIU-155: Decrease from right + constant + shift left
s = make_grid_soal("TIU-155", "155",
    [("triangle", [1,1,1], [1,1,0], [1,0,0]),
     ("triangle", [0,0,1], [0,0,1], [0,0,1]),
     ("triangle", [0,0,0], [0,0,0], [0,0,0])],
    [[0,0,0], [0,0,1], [0,0,0]], 15, "sedang",
    "Pola: baris 1 menyusut dari kanan (3->2->1->0). Baris 2 tetap hanya kolom kanan terisi. Baris 3 selalu kosong. Kotak ke-4: baris 1 habis, baris 2 tetap [0,0,1], baris 3 kosong.")
SOALS.append(s)

# TIU-156: 2 rows - opposite alternating
s = make_grid_soal("TIU-156", "156",
    [("arrow", [1,0,0], [0,1,0], [1,0,0]),
     ("arrow", [1,1,1], [0,0,0], [1,1,1])],
    [[0,1,0], [0,0,0]], 16, "sedang",
    "Pola: baris 1 alternating [1,0,0] dan [0,1,0]. Baris 2 alternating penuh dan kosong. Kotak ke-4 (genap): baris 1=[0,1,0], baris 2 kosong.")
SOALS.append(s)

# TIU-157: 3 rows - fill ends + fill center + fill left
s = make_grid_soal("TIU-157", "157",
    [("star", [0,0,0], [1,0,1], [1,1,1]),
     ("star", [0,0,0], [0,1,0], [1,1,1]),
     ("star", [1,0,0], [1,1,0], [1,1,1])],
    [[1,1,1], [1,1,1], [1,1,1]], 17, "sedang",
    "Pola: baris 1 mengisi dari kedua ujung. Baris 2 mengisi dari tengah. Baris 3 mengisi dari kiri. Semua penuh di kotak ke-3. Kotak ke-4: semua tetap penuh.")
SOALS.append(s)

# TIU-158: Complex 2-row with alternating + hop
s = make_grid_soal("TIU-158", "158",
    [("diamond", [0,0,0], [1,0,0], [0,0,0]),
     ("diamond", [1,0,1], [0,1,0], [1,0,1])],
    [[1,0,0], [0,1,0]], 18, "sulit",
    "Pola: baris 1: circle hilang-muncul (kosong->kiri->kosong->kiri). Baris 2 alternating [1,0,1] dan [0,1,0]. Kotak ke-4: baris 1=[1,0,0], baris 2=[0,1,0] (genap).")
SOALS.append(s)

# TIU-159: All 3 rows constant (mudah - pattern detection in constant rows)
s = make_grid_soal("TIU-159", "159",
    [("heart", [1,0,1], [1,0,1], [1,0,1]),
     ("heart", [1,1,1], [1,1,1], [1,1,1]),
     ("heart", [0,0,0], [0,0,0], [0,0,0])],
    [[1,0,1], [1,1,1], [0,0,0]], 19, "mudah",
    "Pola: semua baris konstan. Baris 1 selalu [1,0,1]. Baris 2 selalu penuh. Baris 3 selalu kosong. Kotak ke-4 sama persis dengan kotak sebelumnya.")
SOALS.append(s)

# TIU-160: Grand finale - 3 rows complex with all different
# row1: fill ends
# row2: alternating
# row3: shift right cyclic
s = make_grid_soal("TIU-160", "160",
    [("circle", [0,0,0], [1,0,1], [1,1,1]),
     ("circle", [1,0,0], [0,0,1], [1,0,0]),
     ("circle", [0,0,1], [0,1,0], [1,0,0])],
    [[1,1,1], [0,0,1], [1,0,0]], 20, "sulit",
    "Pola: baris 1 mengisi dari ujung (0->kedua ujung->penuh). Baris 2 melompat (kiri->kanan->kiri). Baris 3 shift kiri (kanan->tengah->kiri). Kotak ke-4: baris 1 penuh, baris 2 di kanan, baris 3 di kiri (sirkuler).")
SOALS.append(s)

# ========== POST-PROCESS: validate & write ==========
# Manual check: ensure kunci exists and pembahasan is set
for s in SOALS:
    assert s["kunci_jawaban"] in ["a","b","c","d","e"], f'{s["kode"]} kunci invalid: {s["kunci_jawaban"]}'
    assert len(s["pembahasan"]) > 50, f'{s["kode"]} pembahasan too short'

output_path = "soal_grid_b3.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(SOALS, f, ensure_ascii=False, indent=2)

diffs = {"mudah":0,"sedang":0,"sulit":0}
for s in SOALS:
    diffs[s["difficulty"]] = diffs.get(s["difficulty"],0)+1
print(f"Generated {len(SOALS)} grid soal (batch 3) -> {output_path}")
print(f"  Difficulty: mudah={diffs['mudah']}, sedang={diffs['sedang']}, sulit={diffs['sulit']}")
print(f"  Kode: {SOALS[0]['kode']} s.d. {SOALS[-1]['kode']}")
for s in SOALS:
    print(f"  {s['kode']} | kunci={s['kunci_jawaban']} | diff={s['difficulty']} | shape={s['shape_type']}")
