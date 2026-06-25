"""
Generate 20 soal analogi BATCH 2 (TIU-221 s.d. TIU-240) — improvisasi bentuk & kesulitan.
"""
import json

def L(shape, x, y, size, filled=True, z=0, rotation=0):
    return {"shape": shape, "x": round(x,3), "y": round(y,3), "size": round(size,3),
            "filled": filled, "z": z, "rotation": rotation}

# Seeds unik
S = [101,230,345,412,589,623,777,845,901,156,
     237,318,499,552,684,731,823,947,111,263]

SOALS = [
  # === TIU-221: 3 kotak berjejer dirotasi 90 ===
  {
    "kode": "TIU-221", "fraktal": "221",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("square",0.2,0.5,0.18,True,0),
      L("square",0.5,0.5,0.18,True,1),
      L("square",0.8,0.5,0.18,True,2),
    ],
    "frame_c": [
      L("circle",0.2,0.5,0.16,True,0),
      L("circle",0.5,0.5,0.16,False,1),
      L("circle",0.8,0.5,0.16,True,2),
    ],
    "transform_name": "rotate_90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":180},
      {"type":"wrong_rotation","degrees":-90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":1}
    ],
    "pembahasan": "Aturan: rotasi 90 CW. Tiga kotak hitam berjejer horizontal menjadi vertikal setelah rotasi. C (circle: hitam, outline, hitam) -> rotasi 90 = D. Perhatikan perubahan posisi dari horizontal ke vertikal.",
    "difficulty": "mudah", "seed": S[0]
  },
  # === TIU-222: Panah besar + outline kecil, mirror vertical ===
  {
    "kode": "TIU-222", "fraktal": "222",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("arrow",0.5,0.3,0.3,True,0),
      L("circle",0.5,0.7,0.15,False,1),
    ],
    "frame_c": [
      L("arrow",0.5,0.3,0.35,False,0,180),
      L("diamond",0.5,0.7,0.15,True,1),
    ],
    "transform_name": "mirror_vertical",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":0},
      {"type":"resize_layer","index":1,"factor":2.0}
    ],
    "pembahasan": "Aturan: mirror vertikal. Posisi Y terbalik (atas<->bawah). A (arrow hitam atas + circle outline bawah) -> mirror = B (arrow di bawah, circle di atas). C -> D dengan aturan sama.",
    "difficulty": "mudah", "seed": S[1]
  },
  # === TIU-223: Tiga shape berbeda rotasi 180 ===
  {
    "kode": "TIU-223", "fraktal": "223",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("triangle",0.5,0.2,0.25,True,0),
      L("circle",0.5,0.5,0.2,False,1),
      L("diamond",0.5,0.8,0.22,True,2),
    ],
    "frame_c": [
      L("square",0.5,0.2,0.22,False,0),
      L("triangle",0.5,0.5,0.18,True,1),
      L("circle",0.5,0.8,0.2,False,2),
    ],
    "transform_name": "rotate_180",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":2},
      {"type":"remove_layer","index":1}
    ],
    "pembahasan": "Aturan: rotasi 180. Tiga layer vertikal: posisi terbalik (atas->bawah, bawah->atas). C (square outline atas, triangle hitam tengah, circle outline bawah) -> 180 = D. Perhatikan urutan dan posisi.",
    "difficulty": "sedang", "seed": S[2]
  },
  # === TIU-224: Crescents + pentagon, mirror horizontal ===
  {
    "kode": "TIU-224", "fraktal": "224",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("crescent",0.3,0.5,0.35,True,0),
      L("crescent",0.7,0.5,0.35,True,1,180),
    ],
    "frame_c": [
      L("pentagon",0.3,0.5,0.3,False,0),
      L("pentagon",0.7,0.5,0.3,False,1),
    ],
    "transform_name": "mirror_horizontal",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":0},
      {"type":"remove_layer","index":1}
    ],
    "pembahasan": "Aturan: mirror horizontal. Dua crescent saling berhadapan bertukar posisi. A (crescent kiri + crescent kanan) -> mirror = B (crescent kanan + crescent kiri). C -> D dengan aturan sama.",
    "difficulty": "sedang", "seed": S[3]
  },
  # === TIU-225: Segitiga berputar dengan arrow di tengah, rotasi -90 ===
  {
    "kode": "TIU-225", "fraktal": "225",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("triangle",0.2,0.2,0.22,True,0),
      L("arrow",0.5,0.5,0.2,False,1),
      L("triangle",0.8,0.8,0.22,True,2),
    ],
    "frame_c": [
      L("diamond",0.2,0.2,0.2,False,0),
      L("circle",0.5,0.5,0.18,True,1),
      L("diamond",0.8,0.8,0.2,False,2),
    ],
    "transform_name": "rotate_-90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":1},
      {"type":"remove_layer","index":0}
    ],
    "pembahasan": "Aturan: rotasi -90 derajat (CCW). A: dua triangle hitam di pojok + arrow outline tengah -> rotasi -90 = B. C: dua diamond outline di pojok + circle hitam tengah -> rotasi -90 = D. Perhatikan perpindahan posisi pojok.",
    "difficulty": "sulit", "seed": S[4]
  },
  # === TIU-226: Layering 4 elemen, mirror vertical ===
  {
    "kode": "TIU-226", "fraktal": "226",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("circle",0.3,0.3,0.25,True,0),
      L("square",0.7,0.3,0.2,False,1),
      L("triangle",0.3,0.7,0.2,False,2),
      L("diamond",0.7,0.7,0.22,True,3),
    ],
    "frame_c": [
      L("diamond",0.3,0.3,0.22,False,0),
      L("triangle",0.7,0.3,0.18,True,1),
      L("square",0.3,0.7,0.18,True,2),
      L("circle",0.7,0.7,0.22,False,3),
    ],
    "transform_name": "mirror_vertical",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":2},
      {"type":"remove_layer","index":0}
    ],
    "pembahasan": "Aturan: mirror vertikal. Empat elemen di 4 pojok bertukar atas<->bawah. Perhatikan setiap pojok: isi dan shape-nya berubah sesuai mirror vertikal. C -> D: terapkan aturan mirror vertikal yang sama.",
    "difficulty": "sulit", "seed": S[5]
  },
  # === TIU-227: 3 shape horizontal, mirror horizontal ===
  {
    "kode": "TIU-227", "fraktal": "227",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("circle",0.15,0.5,0.18,True,0),
      L("square",0.5,0.5,0.22,False,1),
      L("triangle",0.85,0.5,0.2,True,2),
    ],
    "frame_c": [
      L("diamond",0.15,0.5,0.16,False,0),
      L("pentagon",0.5,0.5,0.2,True,1),
      L("arrow",0.85,0.5,0.18,False,2,90),
    ],
    "transform_name": "mirror_horizontal",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":1},
      {"type":"resize_layer","index":0,"factor":0.3}
    ],
    "pembahasan": "Aturan: mirror horizontal. Urutan kiri<->kanan bertukar total. A (circle kiri, square tengah, triangle kanan) -> mirror = B (triangle kiri, square tengah, circle kanan). C -> D dengan aturan sama.",
    "difficulty": "mudah", "seed": S[6]
  },
  # === TIU-228: Kompleks rotasi 90 dengan arrow ===
  {
    "kode": "TIU-228", "fraktal": "228",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("arrow",0.3,0.3,0.2,True,0,45),
      L("circle",0.7,0.3,0.18,False,1),
      L("arrow",0.5,0.7,0.22,True,2,-45),
    ],
    "frame_c": [
      L("arrow",0.3,0.3,0.18,False,0,90),
      L("diamond",0.7,0.3,0.16,True,1),
      L("arrow",0.5,0.7,0.2,False,2,-90),
    ],
    "transform_name": "rotate_90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":-90},
      {"type":"wrong_rotation","degrees":180},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":2}
    ],
    "pembahasan": "Aturan: rotasi 90 CW. Arrow memiliki orientasi yang berubah saat rotasi. A: arrow 45 kiri-atas + circle outline kanan-atas + arrow -45 bawah -> rotasi 90 = B. C -> D: perhatikan orientasi arrow berubah sesuai rotasi.",
    "difficulty": "sulit", "seed": S[7]
  },
  # === TIU-229: Pentagram + lingkaran kecil, mirror vertical ===
  {
    "kode": "TIU-229", "fraktal": "229",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("pentagon",0.5,0.5,0.5,False,0),
      L("circle",0.3,0.3,0.12,True,1),
      L("circle",0.7,0.3,0.12,True,2),
    ],
    "frame_c": [
      L("circle",0.5,0.5,0.45,True,0),
      L("diamond",0.3,0.3,0.1,False,1),
      L("diamond",0.7,0.3,0.1,False,2),
    ],
    "transform_name": "mirror_vertical",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":0},
      {"type":"remove_layer","index":2}
    ],
    "pembahasan": "Aturan: mirror vertikal. Dua lingkaran kecil di atas pindah ke bawah. A (pentagon outline + 2 circle hitam atas) -> mirror = B (pentagon + 2 circle bawah). C (circle hitam + 2 diamond outline atas) -> D = mirror vertikal dari C.",
    "difficulty": "sedang", "seed": S[8]
  },
  # === TIU-230: Rotasi 180 dengan crescent + square ===
  {
    "kode": "TIU-230", "fraktal": "230",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("crescent",0.3,0.3,0.3,True,0),
      L("square",0.7,0.7,0.25,False,1),
    ],
    "frame_c": [
      L("arrow",0.3,0.3,0.28,False,0,0),
      L("triangle",0.7,0.7,0.22,True,1),
    ],
    "transform_name": "rotate_180",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":-90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":1},
      {"type":"resize_layer","index":0,"factor":1.8}
    ],
    "pembahasan": "Aturan: rotasi 180. A (crescent kiri-atas + square outline kanan-bawah) -> 180 = B (crescent kanan-bawah + square outline kiri-atas). C -> D: terapkan rotasi 180 yang sama.",
    "difficulty": "sedang", "seed": S[9]
  },
  # === TIU-231: 4 shape di 4 sudut, rotasi -90 ===
  {
    "kode": "TIU-231", "fraktal": "231",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("triangle",0.2,0.2,0.2,True,0),
      L("square",0.8,0.2,0.18,False,1),
      L("circle",0.2,0.8,0.18,False,2),
      L("diamond",0.8,0.8,0.2,True,3),
    ],
    "frame_c": [
      L("diamond",0.2,0.2,0.18,False,0),
      L("circle",0.8,0.2,0.16,True,1),
      L("triangle",0.2,0.8,0.18,True,2),
      L("square",0.8,0.8,0.18,False,3),
    ],
    "transform_name": "rotate_-90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"wrong_rotation","degrees":45},
      {"type":"toggle_fill","index":3},
      {"type":"remove_layer","index":1}
    ],
    "pembahasan": "Aturan: rotasi -90 CCW. Empat elemen di 4 sudut: setiap sudut bergeser ke sudut berikutnya berlawanan jarum jam. C -> D dengan rotasi -90 yang sama. Perhatikan perpindahan setiap shape ke sudut yang tepat.",
    "difficulty": "sulit", "seed": S[10]
  },
  # === TIU-232: Segitiga konsentris, mirror horizontal ===
  {
    "kode": "TIU-232", "fraktal": "232",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("triangle",0.5,0.5,0.5,True,0),
      L("triangle",0.5,0.5,0.3,False,1),
      L("triangle",0.5,0.5,0.12,True,2),
    ],
    "frame_c": [
      L("square",0.5,0.5,0.45,False,0),
      L("square",0.5,0.5,0.28,True,1),
      L("square",0.5,0.5,0.12,False,2),
    ],
    "transform_name": "mirror_horizontal",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":0},
      {"type":"toggle_fill","index":2}
    ],
    "pembahasan": "Aturan: mirror horizontal. Tiga shape konsentris (bertumpuk di pusat): segitiga hitam besar, segitiga outline sedang, segitiga hitam kecil. Mirror horizontal tidak mengubah posisi tapi membalik orientasi. C -> D dengan aturan mirror horizontal yang sama.",
    "difficulty": "sedang", "seed": S[11]
  },
  # === TIU-233: Arrow dan circle berpasangan, rotasi 90 ===
  {
    "kode": "TIU-233", "fraktal": "233",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("arrow",0.3,0.5,0.2,True,0,0),
      L("circle",0.3,0.5,0.1,False,1),
      L("square",0.7,0.5,0.2,True,2),
      L("diamond",0.7,0.5,0.1,False,3),
    ],
    "frame_c": [
      L("triangle",0.3,0.5,0.2,False,0,0),
      L("circle",0.3,0.5,0.1,True,1),
      L("arrow",0.7,0.5,0.2,True,2,180),
      L("pentagon",0.7,0.5,0.1,False,3),
    ],
    "transform_name": "rotate_90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":-90},
      {"type":"wrong_rotation","degrees":45},
      {"type":"toggle_fill","index":2},
      {"type":"remove_layer","index":3}
    ],
    "pembahasan": "Aturan: rotasi 90 CW. Dua pasang shape (besar+kecil) di kiri dan kanan. Setelah rotasi: pasangan kiri pindah ke atas, pasangan kanan pindah ke bawah. C -> D: setiap pasangan berotasi 90 derajat.",
    "difficulty": "sulit", "seed": S[12]
  },
  # === TIU-234: 2 crescent berhadapan, mirror vertikal ===
  {
    "kode": "TIU-234", "fraktal": "234",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("crescent",0.5,0.2,0.35,True,0),
      L("crescent",0.5,0.8,0.35,True,1),
    ],
    "frame_c": [
      L("arrow",0.5,0.2,0.3,False,0,0),
      L("arrow",0.5,0.8,0.3,True,1,180),
    ],
    "transform_name": "mirror_vertical",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":1},
      {"type":"resize_layer","index":0,"factor":0.3}
    ],
    "pembahasan": "Aturan: mirror vertikal. Dua crescent saling berhadapan (atas-bawah) bertukar posisi. A -> B: crescent atas-bawah bertukar. C: arrow outline atas + arrow hitam bawah (180) -> mirror = D: arrow hitam bawah pindah ke atas dan sebaliknya.",
    "difficulty": "sedang", "seed": S[13]
  },
  # === TIU-235: Pola segitiga-kotak melingkar, rotasi 180 ===
  {
    "kode": "TIU-235", "fraktal": "235",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("triangle",0.5,0.15,0.2,True,0),
      L("square",0.85,0.5,0.18,False,1),
      L("triangle",0.5,0.85,0.2,True,2),
      L("square",0.15,0.5,0.18,False,3),
    ],
    "frame_c": [
      L("circle",0.5,0.15,0.18,False,0),
      L("diamond",0.85,0.5,0.16,True,1),
      L("circle",0.5,0.85,0.18,False,2),
      L("diamond",0.15,0.5,0.16,True,3),
    ],
    "transform_name": "rotate_180",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":0},
      {"type":"remove_layer","index":2}
    ],
    "pembahasan": "Aturan: rotasi 180. Empat shape di 4 arah mata angin: atas-bawah-kiri-kanan. Rotasi 180: atas<->bawah, kiri<->kanan. C (circle outline atas, diamond hitam kanan, circle outline bawah, diamond hitam kiri) -> 180 = D.",
    "difficulty": "sulit", "seed": S[14]
  },
  # === TIU-236: 3 shape overlap, mirror horizontal ===
  {
    "kode": "TIU-236", "fraktal": "236",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("circle",0.35,0.5,0.4,True,0),
      L("square",0.65,0.5,0.35,False,1),
      L("triangle",0.5,0.5,0.2,True,2),
    ],
    "frame_c": [
      L("diamond",0.35,0.5,0.38,False,0),
      L("circle",0.65,0.5,0.32,True,1),
      L("square",0.5,0.5,0.18,False,2),
    ],
    "transform_name": "mirror_horizontal",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":2},
      {"type":"resize_layer","index":1,"factor":0.4}
    ],
    "pembahasan": "Aturan: mirror horizontal. Tiga shape overlap: kiri-atas bertukar dengan kanan-atas. A (circle hitam kiri + square outline kanan + triangle hitam tengah) -> mirror = B. C -> D dengan aturan yang sama.",
    "difficulty": "mudah", "seed": S[15]
  },
  # === TIU-237: Arrow kompleks berotasi ===
  {
    "kode": "TIU-237", "fraktal": "237",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("arrow",0.3,0.2,0.18,True,0,0),
      L("arrow",0.7,0.2,0.18,True,1,90),
      L("arrow",0.3,0.8,0.18,True,2,-90),
      L("arrow",0.7,0.8,0.18,True,3,180),
    ],
    "frame_c": [
      L("circle",0.3,0.2,0.16,False,0),
      L("diamond",0.7,0.2,0.15,True,1),
      L("triangle",0.3,0.8,0.16,True,2),
      L("square",0.7,0.8,0.15,False,3),
    ],
    "transform_name": "rotate_-90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":90},
      {"type":"wrong_rotation","degrees":45},
      {"type":"toggle_fill","index":1},
      {"type":"remove_layer","index":3}
    ],
    "pembahasan": "Aturan: rotasi -90 CCW. Empat arrow dengan orientasi berbeda di 4 sudut. Setelah rotasi -90: setiap arrow pindah ke sudut berikutnya CCW dan orientasinya berubah. C (4 shape berbeda di 4 sudut) -> rotasi -90 = D.",
    "difficulty": "sulit", "seed": S[16]
  },
  # === TIU-238: Layering dalam, mirror vertikal ===
  {
    "kode": "TIU-238", "fraktal": "238",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("pentagon",0.5,0.5,0.5,False,0),
      L("circle",0.5,0.3,0.15,True,1),
      L("diamond",0.5,0.7,0.12,True,2),
    ],
    "frame_c": [
      L("circle",0.5,0.5,0.45,False,0),
      L("square",0.5,0.3,0.14,True,1),
      L("triangle",0.5,0.7,0.14,False,2),
    ],
    "transform_name": "mirror_vertical",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":1},
      {"type":"resize_layer","index":2,"factor":2.5}
    ],
    "pembahasan": "Aturan: mirror vertikal. Dua elemen kecil di dalam frame: atas dan bawah bertukar. A (pentagon outline + circle hitam atas + diamond hitam bawah) -> mirror = B (pentagon + circle bawah + diamond atas). C -> D dengan aturan sama.",
    "difficulty": "sedang", "seed": S[17]
  },
  # === TIU-239: Rotasi 90, 5 elemen tersebar ===
  {
    "kode": "TIU-239", "fraktal": "239",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("circle",0.5,0.1,0.14,True,0),
      L("square",0.9,0.5,0.14,True,1),
      L("triangle",0.5,0.9,0.14,True,2),
      L("diamond",0.1,0.5,0.14,True,3),
      L("pentagon",0.5,0.5,0.18,False,4),
    ],
    "frame_c": [
      L("diamond",0.5,0.1,0.12,True,0),
      L("triangle",0.9,0.5,0.12,True,1),
      L("circle",0.5,0.9,0.12,True,2),
      L("square",0.1,0.5,0.12,True,3),
      L("arrow",0.5,0.5,0.16,False,4,0),
    ],
    "transform_name": "rotate_90",
    "distractor_specs": [
      {"type":"wrong_rotation","degrees":-90},
      {"type":"wrong_rotation","degrees":45},
      {"type":"mirror_instead"},
      {"type":"remove_layer","index":4}
    ],
    "pembahasan": "Aturan: rotasi 90 CW. Lima elemen: 4 di arah mata angin + 1 di tengah. Setelah rotasi, setiap elemen bergeser ke posisi berikutnya searah jarum jam. C (4 shape + arrow tengah) -> rotasi 90 = D. Perhatikan perpindahan setiap shape.",
    "difficulty": "sulit", "seed": S[18]
  },
  # === TIU-240: Mirror horizontal dengan crescent + arrow ===
  {
    "kode": "TIU-240", "fraktal": "240",
    "narasi_soal": "Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a": [
      L("crescent",0.2,0.3,0.28,True,0),
      L("arrow",0.8,0.3,0.22,True,1,180),
      L("circle",0.5,0.7,0.18,False,2),
    ],
    "frame_c": [
      L("pentagon",0.2,0.3,0.25,False,0),
      L("diamond",0.8,0.3,0.2,False,1),
      L("square",0.5,0.7,0.16,True,2),
    ],
    "transform_name": "mirror_horizontal",
    "distractor_specs": [
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":-90},
      {"type":"toggle_fill","index":2},
      {"type":"remove_layer","index":0}
    ],
    "pembahasan": "Aturan: mirror horizontal. Tiga shape: kiri, kanan, tengah-bawah. Kiri<->kanan bertukar, tengah tetap. A (crescent kiri + arrow kanan + circle tengah-bawah) -> mirror = B. C (pentagon kiri + diamond kanan + kotak hitam tengah-bawah) -> mirror = D.",
    "difficulty": "sedang", "seed": S[19]
  },
]

output_path = "soal_analogi_b2.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(SOALS, f, ensure_ascii=False, indent=2)

# Summary
diffs = {"mudah":0,"sedang":0,"sulit":0}
for s in SOALS:
    d = s["difficulty"]
    diffs[d] = diffs.get(d,0)+1
print(f"Generated {len(SOALS)} soal (batch 2) -> {output_path}")
print(f"  Difficulty: mudah={diffs['mudah']}, sedang={diffs['sedang']}, sulit={diffs['sulit']}")
print(f"  Kode: {SOALS[0]['kode']} s.d. {SOALS[-1]['kode']}")
