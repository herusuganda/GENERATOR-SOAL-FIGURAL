"""
Generate 20 soal analogi (TIU-201 s.d. TIU-220) — output JSON mentah untuk generate_analogy_csv.py
"""
import json

def L(shape, x, y, size, filled=True, z=0, rotation=0):
    return {"shape": shape, "x": x, "y": y, "size": size,
            "filled": filled, "z": z, "rotation": rotation}

SOALS = [
  {
    "kode": "TIU-201", "fraktal": "201",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:? Tentukan pilihan yang tepat.",
    "frame_a": [L("circle",0.5,0.5,0.6,True,0), L("square",0.5,0.5,0.3,False,1)],
    "frame_c": [L("square",0.5,0.5,0.5,True,0), L("triangle",0.5,0.5,0.25,False,1)],
    "transform_name": "rotate_90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":45},
      {"type":"wrong_rotation","degrees":180},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":0}
    ],
    "pembahasan": "Aturan: komposisi berotasi 90 derajat CW. A (lingkaran hitam + kotak outline) -> rotasi 90 = B. C (kotak hitam + segitiga outline) -> rotasi 90 = D. Cari opsi yang menunjukkan hasil rotasi 90 derajat dari C.",
    "difficulty": "sedang", "seed": 42
  },
  {
    "kode": "TIU-202", "fraktal": "202",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:? Tentukan pilihan yang tepat.",
    "frame_a": [L("circle",0.3,0.3,0.35,True,0), L("diamond",0.7,0.7,0.3,False,1)],
    "frame_c": [L("square",0.3,0.3,0.3,True,0), L("circle",0.7,0.7,0.25,False,1)],
    "transform_name": "mirror_horizontal",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":0},
      {"type":"remove_layer","index":1}
    ],
    "pembahasan": "Aturan: mirror horizontal (kiri<->kanan). A: circle hitam kiri-atas + diamond outline kanan-bawah -> mirror = B: circle di kanan + diamond di kiri. C -> D dengan aturan sama.",
    "difficulty": "sedang", "seed": 57
  },
  {
    "kode": "TIU-203", "fraktal": "203",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:? Tentukan pilihan yang tepat.",
    "frame_a": [L("circle",0.5,0.5,0.55,True,0), L("triangle",0.3,0.3,0.2,True,1), L("square",0.7,0.7,0.18,False,2)],
    "frame_c": [L("diamond",0.5,0.5,0.5,False,0), L("circle",0.3,0.3,0.18,True,1), L("triangle",0.7,0.7,0.18,True,2)],
    "transform_name": "rotate_-90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"wrong_rotation","degrees":180},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":1}
    ],
    "pembahasan": "Aturan: rotasi -90 derajat (CCW). Tiga layer berotasi bersama. A -> rotasi -90 = B. C -> rotasi -90 = D. Perhatikan perubahan posisi setiap elemen.",
    "difficulty": "sulit", "seed": 88
  },
  {
    "kode": "TIU-204", "fraktal": "204",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("crescent",0.5,0.5,0.5,True,0), L("circle",0.5,0.5,0.2,False,1)],
    "frame_c": [L("pentagon",0.5,0.5,0.45,True,0), L("square",0.5,0.5,0.2,False,1)],
    "transform_name": "mirror_vertical",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":1},
      {"type":"remove_layer","index":0}
    ],
    "pembahasan": "Aturan: mirror vertikal (atas<->bawah). Dua layer bertumpuk di pusat. Karena posisi di pusat, efek mirror vertikal adalah membalik orientasi shape. Terapkan aturan sama dari C ke D.",
    "difficulty": "sedang", "seed": 13
  },
  {
    "kode": "TIU-205", "fraktal": "205",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("square",0.4,0.4,0.3,True,0), L("triangle",0.6,0.6,0.25,True,1)],
    "frame_c": [L("diamond",0.3,0.3,0.28,True,0), L("circle",0.7,0.7,0.22,True,1)],
    "transform_name": "rotate_180",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":0},
      {"type":"resize_layer","index":1,"factor":0.5}
    ],
    "pembahasan": "Aturan: rotasi 180 derajat. Semua elemen berputar 180 mengelilingi pusat. A (kotak kiri-atas + segitiga kanan-bawah) -> 180 = B (kotak kanan-bawah + segitiga kiri-atas). C -> D dengan aturan sama.",
    "difficulty": "sedang", "seed": 91
  },
  {
    "kode": "TIU-206", "fraktal": "206",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("circle",0.5,0.3,0.3,True,0), L("diamond",0.5,0.7,0.25,True,1), L("arrow",0.5,0.5,0.15,False,2)],
    "frame_c": [L("triangle",0.5,0.3,0.28,False,0), L("square",0.5,0.7,0.25,True,1), L("circle",0.5,0.5,0.15,True,2)],
    "transform_name": "rotate_90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":45},
      {"type":"wrong_rotation","degrees":-90},
      {"type":"toggle_fill","index":2},
      {"type":"remove_layer","index":0}
    ],
    "pembahasan": "Aturan: rotasi 90 CW. Tiga layer vertikal berotasi: circle atas, diamond bawah, arrow tengah. C (triangle outline atas, square hitam bawah, circle hitam tengah) -> rotasi 90 = D.",
    "difficulty": "sulit", "seed": 24
  },
  {
    "kode": "TIU-207", "fraktal": "207",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("pentagon",0.7,0.5,0.4,False,0), L("circle",0.3,0.5,0.3,True,1)],
    "frame_c": [L("diamond",0.7,0.5,0.35,False,0), L("square",0.3,0.5,0.3,True,1)],
    "transform_name": "mirror_horizontal",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":1},
      {"type":"resize_layer","index":0,"factor":1.5}
    ],
    "pembahasan": "Aturan: mirror horizontal. Elemen di kiri pindah ke kanan dan sebaliknya. A (pentagon outline kanan + circle hitam kiri) -> mirror = B. C (diamond outline kanan + kotak hitam kiri) -> mirror = D.",
    "difficulty": "mudah", "seed": 66
  },
  {
    "kode": "TIU-208", "fraktal": "208",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("triangle",0.3,0.3,0.3,True,0), L("square",0.7,0.5,0.25,False,1), L("circle",0.5,0.7,0.2,False,2)],
    "frame_c": [L("diamond",0.3,0.3,0.28,True,0), L("circle",0.7,0.5,0.22,False,1), L("triangle",0.5,0.7,0.2,False,2)],
    "transform_name": "rotate_-90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"wrong_rotation","degrees":-45},
      {"type":"toggle_fill","index":0},
      {"type":"remove_layer","index":2}
    ],
    "pembahasan": "Aturan: rotasi -90 derajat (CCW). Tiga layer dengan posisi berbeda berotasi bersama. C (diamond hitam kiri-atas, circle outline kanan-tengah, triangle outline tengah-bawah) -> rotasi -90 = D.",
    "difficulty": "sulit", "seed": 35
  },
  {
    "kode": "TIU-209", "fraktal": "209",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("diamond",0.3,0.5,0.3,True,0), L("crescent",0.7,0.5,0.25,False,1)],
    "frame_c": [L("circle",0.3,0.5,0.28,True,0), L("pentagon",0.7,0.5,0.22,False,1)],
    "transform_name": "mirror_vertical",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":1},
      {"type":"resize_layer","index":0,"factor":0.3}
    ],
    "pembahasan": "Aturan: mirror vertikal. Posisi Y berubah (atas<->bawah). A (diamond hitam kiri + crescent outline kanan) -> mirror vertikal = B. C -> D = mirror vertikal dari C.",
    "difficulty": "mudah", "seed": 79
  },
  {
    "kode": "TIU-210", "fraktal": "210",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("arrow",0.5,0.5,0.4,True,0), L("circle",0.3,0.3,0.18,True,1), L("square",0.7,0.7,0.16,False,2)],
    "frame_c": [L("triangle",0.5,0.5,0.35,True,0), L("diamond",0.3,0.3,0.16,True,1), L("circle",0.7,0.7,0.16,False,2)],
    "transform_name": "rotate_180",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":2},
      {"type":"remove_layer","index":1}
    ],
    "pembahasan": "Aturan: rotasi 180. A (arrow tengah + circle kiri-atas + square outline kanan-bawah) -> 180 = B. C (triangle tengah + diamond kiri-atas + circle outline kanan-bawah) -> 180 = D.",
    "difficulty": "sulit", "seed": 11
  },
  {
    "kode": "TIU-211", "fraktal": "211",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("square",0.2,0.2,0.25,False,0), L("square",0.8,0.2,0.25,False,1), L("square",0.5,0.6,0.3,True,2)],
    "frame_c": [L("triangle",0.2,0.2,0.25,True,0), L("triangle",0.8,0.2,0.25,True,1), L("triangle",0.5,0.6,0.3,False,2)],
    "transform_name": "rotate_90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":-90},
      {"type":"wrong_rotation","degrees":180},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":2}
    ],
    "pembahasan": "Aturan: rotasi 90 CW. A (2 kotak outline di atas + 1 kotak hitam di bawah) -> rotasi 90 = B. C (2 segitiga hitam di atas + 1 segitiga outline di bawah) -> rotasi 90 = D.",
    "difficulty": "sedang", "seed": 50
  },
  {
    "kode": "TIU-212", "fraktal": "212",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("circle",0.5,0.2,0.3,True,0), L("diamond",0.5,0.8,0.3,True,1)],
    "frame_c": [L("diamond",0.5,0.2,0.28,False,0), L("circle",0.5,0.8,0.28,False,1)],
    "transform_name": "mirror_horizontal",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":0},
      {"type":"toggle_fill","index":1}
    ],
    "pembahasan": "Aturan: mirror horizontal. A (circle hitam atas + diamond hitam bawah) -> mirror horizontal = B. C (diamond outline atas + circle outline bawah) -> D = mirror horizontal dari C.",
    "difficulty": "sedang", "seed": 33
  },
  {
    "kode": "TIU-213", "fraktal": "213",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("circle",0.3,0.5,0.35,True,0), L("triangle",0.5,0.3,0.2,False,1), L("square",0.7,0.5,0.18,False,2)],
    "frame_c": [L("diamond",0.3,0.5,0.32,False,0), L("square",0.5,0.3,0.18,True,1), L("triangle",0.7,0.5,0.18,False,2)],
    "transform_name": "rotate_180",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":-90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":1},
      {"type":"remove_layer","index":2}
    ],
    "pembahasan": "Aturan: rotasi 180. A (circle kiri + triangle atas + square kanan) -> 180 = B. C (diamond kiri + square hitam atas + triangle kanan) -> 180 = D.",
    "difficulty": "sedang", "seed": 72
  },
  {
    "kode": "TIU-214", "fraktal": "214",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("crescent",0.5,0.5,0.45,True,0), L("pentagon",0.4,0.4,0.18,False,1), L("pentagon",0.6,0.6,0.18,False,2)],
    "frame_c": [L("square",0.5,0.5,0.4,False,0), L("circle",0.4,0.4,0.16,True,1), L("circle",0.6,0.6,0.16,True,2)],
    "transform_name": "rotate_-90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"wrong_rotation","degrees":180},
      {"type":"mirror_instead"},
      {"type":"remove_layer","index":0}
    ],
    "pembahasan": "Aturan: rotasi -90 derajat (CCW). A (crescent hitam tengah + 2 pentagon outline pojok) -> rotasi -90 = B. C (square outline tengah + 2 circle hitam pojok) -> rotasi -90 = D.",
    "difficulty": "sulit", "seed": 18
  },
  {
    "kode": "TIU-215", "fraktal": "215",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("square",0.2,0.5,0.3,True,0), L("circle",0.8,0.5,0.3,False,1)],
    "frame_c": [L("circle",0.2,0.5,0.3,True,0), L("diamond",0.8,0.5,0.28,False,1)],
    "transform_name": "mirror_horizontal",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":0},
      {"type":"resize_layer","index":1,"factor":2.0}
    ],
    "pembahasan": "Aturan: mirror horizontal. A (kotak hitam kiri + lingkaran outline kanan) -> mirror = B (kotak hitam kanan + lingkaran outline kiri). C (lingkaran hitam kiri + diamond outline kanan) -> mirror = D.",
    "difficulty": "mudah", "seed": 95
  },
  {
    "kode": "TIU-216", "fraktal": "216",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("triangle",0.5,0.2,0.3,True,0), L("diamond",0.3,0.8,0.25,False,1), L("circle",0.7,0.8,0.2,False,2)],
    "frame_c": [L("square",0.5,0.2,0.28,False,0), L("triangle",0.3,0.8,0.22,True,1), L("diamond",0.7,0.8,0.2,False,2)],
    "transform_name": "rotate_90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":-90},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":1},
      {"type":"remove_layer","index":2}
    ],
    "pembahasan": "Aturan: rotasi 90 CW. A (triangle hitam atas + diamond outline kiri-bawah + circle outline kanan-bawah) -> rotasi 90 = B. C -> rotasi 90 = D.",
    "difficulty": "sulit", "seed": 29
  },
  {
    "kode": "TIU-217", "fraktal": "217",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("arrow",0.5,0.5,0.5,True,0), L("triangle",0.5,0.5,0.2,False,1)],
    "frame_c": [L("circle",0.5,0.5,0.45,True,0), L("square",0.5,0.5,0.2,False,1)],
    "transform_name": "rotate_180",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":1},
      {"type":"resize_layer","index":0,"factor":0.3}
    ],
    "pembahasan": "Aturan: rotasi 180. Dua layer bertumpuk di pusat. A (arrow hitam + triangle outline) -> 180 = B (arrow terbalik). C (circle hitam + square outline) -> 180 = D.",
    "difficulty": "mudah", "seed": 61
  },
  {
    "kode": "TIU-218", "fraktal": "218",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("pentagon",0.3,0.3,0.3,True,0), L("pentagon",0.7,0.7,0.3,False,1)],
    "frame_c": [L("circle",0.3,0.3,0.28,True,0), L("square",0.7,0.7,0.28,False,1)],
    "transform_name": "mirror_vertical",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":-90},
      {"type":"toggle_fill","index":0},
      {"type":"remove_layer","index":1}
    ],
    "pembahasan": "Aturan: mirror vertikal. A (pentagon hitam kiri-atas + pentagon outline kanan-bawah) -> mirror vertikal = B (pentagon hitam kiri-bawah + pentagon outline kanan-atas). C -> mirror = D.",
    "difficulty": "sedang", "seed": 44
  },
  {
    "kode": "TIU-219", "fraktal": "219",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("circle",0.2,0.5,0.2,True,0), L("circle",0.5,0.5,0.35,False,1), L("circle",0.8,0.5,0.2,True,2)],
    "frame_c": [L("square",0.2,0.5,0.2,False,0), L("square",0.5,0.5,0.35,True,1), L("square",0.8,0.5,0.2,False,2)],
    "transform_name": "mirror_horizontal",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":1},
      {"type":"resize_layer","index":0,"factor":0.3}
    ],
    "pembahasan": "Aturan: mirror horizontal. Tiga shape sejajar: hitam kiri + outline tengah + hitam kanan. Setelah mirror: kiri<->kanan bertukar. C (tiga kotak: outline kiri, hitam tengah, outline kanan) -> mirror = D (outline kanan, hitam tengah, outline kiri).",
    "difficulty": "mudah", "seed": 83
  },
  {
    "kode": "TIU-220", "fraktal": "220",
    "narasi_soal": "Perhatikan analogi figural berikut. A:B = C:?",
    "frame_a": [L("diamond",0.3,0.3,0.25,True,0), L("triangle",0.7,0.3,0.22,False,1), L("crescent",0.5,0.7,0.3,True,2)],
    "frame_c": [L("square",0.3,0.3,0.22,False,0), L("circle",0.7,0.3,0.2,True,1), L("pentagon",0.5,0.7,0.28,False,2)],
    "transform_name": "rotate_-90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"wrong_rotation","degrees":-45},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":2}
    ],
    "pembahasan": "Aturan: rotasi -90 derajat (CCW). A (diamond hitam kiri-atas, triangle outline kanan-atas, crescent hitam tengah-bawah) -> rotasi -90 = B. C -> rotasi -90 = D.",
    "difficulty": "sulit", "seed": 7
  }
]

output_path = "soal_analogi_20.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(SOALS, f, ensure_ascii=False, indent=2)

print(f"Generated {len(SOALS)} raw analogy questions -> {output_path}")
