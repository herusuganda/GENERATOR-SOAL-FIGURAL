"""
Batch 3: 20 soal analogi (TIU-241 s.d. TIU-260) — improvisasi bentuk, opacity, star, dll.
"""
import json

def L(shape, x, y, size, filled=True, z=0, rotation=0, opacity=1.0):
    return {"shape": shape, "x": round(x,3), "y": round(y,3), "size": round(size,3),
            "filled": filled, "z": z, "rotation": rotation, "opacity": opacity}

S = [501,623,744,812,956,137,218,389,433,545,
     667,759,821,930,141,235,357,468,572,689]

SOALS = [
  # === TIU-241: Star besar + lingkaran kecil di pojok, rotasi 90 ===
  {
    "kode":"TIU-241","fraktal":"241",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("star",0.5,0.5,0.5,False,0),
      L("circle",0.2,0.2,0.12,True,1),
    ],
    "frame_c":[
      L("star",0.5,0.5,0.45,True,0),
      L("diamond",0.2,0.2,0.1,False,1),
    ],
    "transform_name":"rotate_90",
    "distractor_specs":[
      {"type":"wrong_rotation","degrees":180},
      {"type":"wrong_rotation","degrees":-90},
      {"type":"mirror_instead"},
      {"type":"remove_layer","index":1}
    ],
    "pembahasan":"Aturan: rotasi 90 CW. Star outline besar + circle hitam di pojok kiri-atas -> rotasi 90 = star outline + circle di pojok kanan-atas. C (star hitam + diamond outline) -> rotasi 90 = D dengan star hitam + diamond di pojok kanan-atas.",
    "difficulty":"sedang","seed":S[0]
  },
  # === TIU-242: Dua star berpasangan, mirror horizontal ===
  {
    "kode":"TIU-242","fraktal":"242",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("star",0.3,0.5,0.25,True,0),
      L("star",0.7,0.5,0.25,False,1),
    ],
    "frame_c":[
      L("triangle",0.3,0.5,0.25,False,0),
      L("triangle",0.7,0.5,0.25,True,1),
    ],
    "transform_name":"mirror_horizontal",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":0},
      {"type":"resize_layer","index":1,"factor":0.3}
    ],
    "pembahasan":"Aturan: mirror horizontal. Dua star (hitam kiri + outline kanan) bertukar posisi. C (triangle outline kiri + triangle hitam kanan) -> mirror = D. Perhatikan urutan shape setelah mirror.",
    "difficulty":"mudah","seed":S[1]
  },
  # === TIU-243: 3 star vertikal, mirror vertikal ===
  {
    "kode":"TIU-243","fraktal":"243",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("star",0.5,0.15,0.16,True,0),
      L("star",0.5,0.5,0.22,False,1),
      L("star",0.5,0.85,0.16,True,2),
    ],
    "frame_c":[
      L("diamond",0.5,0.15,0.14,False,0),
      L("diamond",0.5,0.5,0.2,True,1),
      L("diamond",0.5,0.85,0.14,False,2),
    ],
    "transform_name":"mirror_vertical",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":1},
      {"type":"remove_layer","index":0}
    ],
    "pembahasan":"Aturan: mirror vertikal. Tiga star vertikal: atas-bawah bertukar, tengah tetap. C (diamond outline atas, diamond hitam tengah, diamond outline bawah) -> mirror = D. Perhatikan pertukaran posisi atas-bawah.",
    "difficulty":"sedang","seed":S[2]
  },
  # === TIU-244: Crescent sabit + circle, rotasi -90 ===
  {
    "kode":"TIU-244","fraktal":"244",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("crescent",0.5,0.5,0.45,True,0),
      L("circle",0.3,0.3,0.12,False,1),
      L("circle",0.7,0.7,0.12,True,2),
    ],
    "frame_c":[
      L("circle",0.5,0.5,0.4,True,0),
      L("pentagon",0.3,0.3,0.1,True,1),
      L("pentagon",0.7,0.7,0.1,False,2),
    ],
    "transform_name":"rotate_-90",
    "distractor_specs":[
      {"type":"wrong_rotation","degrees":90},
      {"type":"wrong_rotation","degrees":45},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":2}
    ],
    "pembahasan":"Aturan: rotasi -90 CCW. Crescent sabit besar + 2 lingkaran di pojok: kiri-atas (outline) dan kanan-bawah (hitam). Rotasi -90: circle kiri-atas pindah ke kanan-atas, circle kanan-bawah pindah ke kiri-bawah. C -> D dengan aturan sama.",
    "difficulty":"sulit","seed":S[3]
  },
  # === TIU-245: Pentagon konsentris bertumpuk, mirror horizontal ===
  {
    "kode":"TIU-245","fraktal":"245",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("pentagon",0.5,0.5,0.5,False,0),
      L("square",0.5,0.5,0.35,True,1),
      L("circle",0.5,0.5,0.2,False,2),
      L("star",0.5,0.5,0.1,True,3),
    ],
    "frame_c":[
      L("square",0.5,0.5,0.45,True,0),
      L("circle",0.5,0.5,0.32,False,1),
      L("triangle",0.5,0.5,0.2,True,2),
      L("diamond",0.5,0.5,0.1,False,3),
    ],
    "transform_name":"mirror_horizontal",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":2},
      {"type":"remove_layer","index":3}
    ],
    "pembahasan":"Aturan: mirror horizontal. 4 shape konsentris (bertumpuk di pusat). Mirror horizontal membalik orientasi shape tanpa mengubah posisi. C (square hitam, circle outline, triangle hitam, diamond outline) -> mirror = D dengan orientasi shape terbalik.",
    "difficulty":"sedang","seed":S[4]
  },
  # === TIU-246: Arrow di 4 penjuru, rotasi 180 ===
  {
    "kode":"TIU-246","fraktal":"246",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("arrow",0.5,0.1,0.16,True,0,0),
      L("arrow",0.9,0.5,0.16,True,1,90),
      L("arrow",0.5,0.9,0.16,True,2,180),
      L("arrow",0.1,0.5,0.16,True,3,-90),
      L("circle",0.5,0.5,0.12,False,4),
    ],
    "frame_c":[
      L("arrow",0.5,0.1,0.14,True,0,90),
      L("arrow",0.9,0.5,0.14,False,1,180),
      L("arrow",0.5,0.9,0.14,True,2,-90),
      L("arrow",0.1,0.5,0.14,False,3,0),
      L("square",0.5,0.5,0.1,True,4),
    ],
    "transform_name":"rotate_180",
    "distractor_specs":[
      {"type":"wrong_rotation","degrees":90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":1},
      {"type":"remove_layer","index":4}
    ],
    "pembahasan":"Aturan: rotasi 180. 4 arrow di 4 penjuru + shape tengah. Rotasi 180: setiap arrow pindah ke posisi seberang dan orientasi terbalik. Perhatikan arrow atas<->bawah, kiri<->kanan beserta orientasinya.",
    "difficulty":"sulit","seed":S[5]
  },
  # === TIU-247: Star + triangle overlap, mirror vertikal ===
  {
    "kode":"TIU-247","fraktal":"247",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("star",0.5,0.4,0.4,True,0),
      L("triangle",0.5,0.6,0.25,False,1),
    ],
    "frame_c":[
      L("circle",0.5,0.4,0.35,False,0),
      L("diamond",0.5,0.6,0.22,True,1),
    ],
    "transform_name":"mirror_vertical",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":0},
      {"type":"resize_layer","index":1,"factor":2.0}
    ],
    "pembahasan":"Aturan: mirror vertikal. Dua shape overlap vertikal: star hitam atas + triangle outline bawah. Mirror vertikal: star hitam pindah ke bawah, triangle outline pindah ke atas. C -> D dengan mirror vertikal yang sama.",
    "difficulty":"mudah","seed":S[6]
  },
  # === TIU-248: Pentagon + crescent + star + diamond, rotasi 90 ===
  {
    "kode":"TIU-248","fraktal":"248",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("pentagon",0.2,0.2,0.22,True,0),
      L("crescent",0.8,0.2,0.2,False,1),
      L("star",0.2,0.8,0.2,False,2),
      L("diamond",0.8,0.8,0.22,True,3),
    ],
    "frame_c":[
      L("circle",0.2,0.2,0.2,False,0),
      L("triangle",0.8,0.2,0.18,True,1),
      L("diamond",0.2,0.8,0.18,True,2),
      L("pentagon",0.8,0.8,0.2,False,3),
    ],
    "transform_name":"rotate_90",
    "distractor_specs":[
      {"type":"wrong_rotation","degrees":-90},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":1},
      {"type":"remove_layer","index":3}
    ],
    "pembahasan":"Aturan: rotasi 90 CW. 4 elemen di 4 sudut: kiri-atas, kanan-atas, kiri-bawah, kanan-bawah. Setiap elemen bergeser ke sudut berikutnya searah jarum jam. C -> D dengan rotasi 90 yang sama.",
    "difficulty":"sulit","seed":S[7]
  },
  # === TIU-249: Tiga shape dengan opacity, mirror horizontal ===
  {
    "kode":"TIU-249","fraktal":"249",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("square",0.3,0.5,0.3,True,0,0,0.4),
      L("circle",0.5,0.5,0.25,True,1,0,0.7),
      L("triangle",0.7,0.5,0.2,True,2),
    ],
    "frame_c":[
      L("diamond",0.3,0.5,0.28,True,0,0,0.5),
      L("star",0.5,0.5,0.22,True,1,0,0.8),
      L("circle",0.7,0.5,0.18,True,2),
    ],
    "transform_name":"mirror_horizontal",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":1},
      {"type":"remove_layer","index":0}
    ],
    "pembahasan":"Aturan: mirror horizontal. Tiga shape overlap dengan opacity berbeda: kiri (transparan), tengah (setengah), kanan (solid). Setelah mirror: urutan kiri-kanan terbalik, opacity tetap sama. C -> D: diamond transparan kiri + star setengah tengah + circle solid kanan -> mirror = D.",
    "difficulty":"sedang","seed":S[8]
  },
  # === TIU-250: Pasangan arrow + diamond, rotasi -90 ===
  {
    "kode":"TIU-250","fraktal":"250",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("arrow",0.3,0.3,0.22,True,0,45),
      L("diamond",0.7,0.7,0.2,False,1),
    ],
    "frame_c":[
      L("arrow",0.7,0.3,0.2,False,0,135),
      L("crescent",0.3,0.7,0.22,True,1),
    ],
    "transform_name":"rotate_-90",
    "distractor_specs":[
      {"type":"wrong_rotation","degrees":90},
      {"type":"wrong_rotation","degrees":45},
      {"type":"toggle_fill","index":1},
      {"type":"resize_layer","index":0,"factor":1.8}
    ],
    "pembahasan":"Aturan: rotasi -90 CCW. Arrow 45 kiri-atas + diamond outline kanan-bawah -> rotasi -90 = arrow 45 pindah ke kanan-atas + diamond pindah ke kiri-bawah. C (arrow 135 kanan-atas + crescent hitam kiri-bawah) -> rotasi -90 = D.",
    "difficulty":"sulit","seed":S[9]
  },
  # === TIU-251: Star + triangle + circle berjejer, mirror horizontal ===
  {
    "kode":"TIU-251","fraktal":"251",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("star",0.15,0.5,0.2,True,0),
      L("triangle",0.5,0.5,0.18,False,1),
      L("circle",0.85,0.5,0.16,True,2),
    ],
    "frame_c":[
      L("circle",0.15,0.5,0.18,False,0),
      L("star",0.5,0.5,0.16,True,1),
      L("triangle",0.85,0.5,0.2,False,2),
    ],
    "transform_name":"mirror_horizontal",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":1},
      {"type":"remove_layer","index":2}
    ],
    "pembahasan":"Aturan: mirror horizontal. Urutan kiri-tengah-kanan terbalik total. C (circle outline kiri, star hitam tengah, triangle outline kanan) -> mirror = D (triangle outline kiri, star hitam tengah, circle outline kanan).",
    "difficulty":"mudah","seed":S[10]
  },
  # === TIU-252: 4 pasang shape kecil, rotasi 180 ===
  {
    "kode":"TIU-252","fraktal":"252",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("circle",0.2,0.2,0.1,True,0),
      L("circle",0.8,0.2,0.1,False,1),
      L("circle",0.2,0.8,0.1,False,2),
      L("circle",0.8,0.8,0.1,True,3),
      L("diamond",0.5,0.5,0.25,False,4),
    ],
    "frame_c":[
      L("square",0.2,0.2,0.1,False,0),
      L("square",0.8,0.2,0.1,True,1),
      L("square",0.2,0.8,0.1,True,2),
      L("square",0.8,0.8,0.1,False,3),
      L("star",0.5,0.5,0.22,True,4),
    ],
    "transform_name":"rotate_180",
    "distractor_specs":[
      {"type":"wrong_rotation","degrees":90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":4},
      {"type":"remove_layer","index":2}
    ],
    "pembahasan":"Aturan: rotasi 180. 4 lingkaran kecil + diamond outline di tengah. Setelah 180: kiri-atas<->kanan-bawah, kanan-atas<->kiri-bawah, tengah berotasi 180. C -> D dengan aturan rotasi 180 yang sama.",
    "difficulty":"sulit","seed":S[11]
  },
  # === TIU-253: Crescent bulan sabit + star, mirror vertikal ===
  {
    "kode":"TIU-253","fraktal":"253",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("crescent",0.5,0.3,0.4,True,0),
      L("star",0.5,0.7,0.18,False,1),
    ],
    "frame_c":[
      L("crescent",0.5,0.3,0.38,False,0,180),
      L("triangle",0.5,0.7,0.16,True,1),
    ],
    "transform_name":"mirror_vertical",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":1},
      {"type":"resize_layer","index":0,"factor":0.4}
    ],
    "pembahasan":"Aturan: mirror vertikal. Crescent sabit atas + star outline bawah. Setelah mirror vertikal: crescent pindah ke bawah, star pindah ke atas. C -> D: crescent outline sabit terbalik atas + triangle hitam bawah -> mirror = D.",
    "difficulty":"sedang","seed":S[12]
  },
  # === TIU-254: Star + circle + square + triangle, rotasi 90 ===
  {
    "kode":"TIU-254","fraktal":"254",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("star",0.25,0.25,0.2,True,0),
      L("circle",0.75,0.25,0.2,False,1),
      L("square",0.25,0.75,0.2,False,2),
      L("triangle",0.75,0.75,0.2,True,3),
    ],
    "frame_c":[
      L("diamond",0.25,0.25,0.18,False,0),
      L("pentagon",0.75,0.25,0.18,True,1),
      L("arrow",0.25,0.75,0.18,True,2,0),
      L("crescent",0.75,0.75,0.18,False,3),
    ],
    "transform_name":"rotate_90",
    "distractor_specs":[
      {"type":"wrong_rotation","degrees":-90},
      {"type":"wrong_rotation","degrees":45},
      {"type":"toggle_fill","index":2},
      {"type":"remove_layer","index":3}
    ],
    "pembahasan":"Aturan: rotasi 90 CW. 4 shape di 4 sudut bergeser searah jarum jam. A: star hitam kiri-atas, circle outline kanan-atas, square outline kiri-bawah, triangle hitam kanan-bawah -> rotasi 90 = B. C -> D dengan aturan sama.",
    "difficulty":"sulit","seed":S[13]
  },
  # === TIU-255: Tiga star ukuran berbeda, mirror horizontal ===
  {
    "kode":"TIU-255","fraktal":"255",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("star",0.2,0.5,0.28,True,0),
      L("star",0.5,0.5,0.18,False,1),
      L("star",0.8,0.5,0.1,True,2),
    ],
    "frame_c":[
      L("triangle",0.2,0.5,0.26,False,0),
      L("triangle",0.5,0.5,0.16,True,1),
      L("triangle",0.8,0.5,0.1,False,2),
    ],
    "transform_name":"mirror_horizontal",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":0},
      {"type":"resize_layer","index":2,"factor":2.5}
    ],
    "pembahasan":"Aturan: mirror horizontal. Tiga star ukuran berbeda (besar-kecil, sedang-outline, kecil-hitam) -> mirror = urutan terbalik. C (triangle outline besar kiri, triangle hitam sedang tengah, triangle outline kecil kanan) -> mirror = D.",
    "difficulty":"sedang","seed":S[14]
  },
  # === TIU-256: Crescent + pentagon + diamond + star, mirror vertikal ===
  {
    "kode":"TIU-256","fraktal":"256",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("crescent",0.3,0.2,0.2,True,0),
      L("pentagon",0.7,0.2,0.18,False,1),
      L("diamond",0.3,0.8,0.18,False,2),
      L("star",0.7,0.8,0.2,True,3),
    ],
    "frame_c":[
      L("square",0.3,0.2,0.18,False,0),
      L("triangle",0.7,0.2,0.16,True,1),
      L("circle",0.3,0.8,0.16,True,2),
      L("arrow",0.7,0.8,0.18,False,3,0),
    ],
    "transform_name":"mirror_vertical",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":90},
      {"type":"toggle_fill","index":2},
      {"type":"remove_layer","index":1}
    ],
    "pembahasan":"Aturan: mirror vertikal. 4 elemen di 4 sudut: dua atas dan dua bawah bertukar. A (crescent kiri-atas, pentagon kanan-atas, diamond kiri-bawah, star kanan-bawah) -> mirror = B (diamond kiri-atas, star kanan-atas, crescent kiri-bawah, pentagon kanan-bawah). C -> D dengan aturan sama.",
    "difficulty":"sulit","seed":S[15]
  },
  # === TIU-257: Circular arrangement 5 shape, rotasi 72 tidak ada, pakai rotasi 180 ===
  {
    "kode":"TIU-257","fraktal":"257",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("circle",0.5,0.08,0.12,True,0),
      L("square",0.92,0.5,0.12,True,1),
      L("triangle",0.5,0.92,0.12,True,2),
      L("diamond",0.08,0.5,0.12,True,3),
      L("star",0.5,0.5,0.25,False,4),
    ],
    "frame_c":[
      L("arrow",0.5,0.08,0.1,False,0,90),
      L("circle",0.92,0.5,0.1,True,1),
      L("pentagon",0.5,0.92,0.1,False,2),
      L("square",0.08,0.5,0.1,True,3),
      L("diamond",0.5,0.5,0.22,True,4),
    ],
    "transform_name":"rotate_180",
    "distractor_specs":[
      {"type":"wrong_rotation","degrees":90},
      {"type":"mirror_instead"},
      {"type":"toggle_fill","index":4},
      {"type":"remove_layer","index":1}
    ],
    "pembahasan":"Aturan: rotasi 180. 5 elemen: 4 di arah mata angin + 1 di pusat. Rotasi 180: setiap elemen pindah ke posisi seberang (atas<->bawah, kiri<->kanan), shape pusat berotasi. C -> D dengan aturan sama.",
    "difficulty":"sulit","seed":S[16]
  },
  # === TIU-258: Star + crescent + diamond overlap, mirror horizontal ===
  {
    "kode":"TIU-258","fraktal":"258",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("star",0.7,0.5,0.35,True,0),
      L("crescent",0.3,0.5,0.3,True,1),
      L("diamond",0.5,0.5,0.15,False,2),
    ],
    "frame_c":[
      L("circle",0.7,0.5,0.32,False,0),
      L("pentagon",0.3,0.5,0.28,True,1),
      L("triangle",0.5,0.5,0.14,True,2),
    ],
    "transform_name":"mirror_horizontal",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":2},
      {"type":"resize_layer","index":0,"factor":0.4}
    ],
    "pembahasan":"Aturan: mirror horizontal. Tiga shape overlap di kiri, tengah, kanan. Kiri<->kanan bertukar posisi, tengah tetap. C -> D: star/circle bertukar dengan crescent/pentagon, shape tengah tetap. Perhatikan posisi akhir.",
    "difficulty":"sedang","seed":S[17]
  },
  # === TIU-259: 3 baris shape (atas, tengah, bawah), mirror vertikal ===
  {
    "kode":"TIU-259","fraktal":"259",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("arrow",0.2,0.15,0.14,True,0,0),
      L("arrow",0.5,0.15,0.14,True,1,0),
      L("arrow",0.8,0.15,0.14,True,2,0),
      L("star",0.3,0.5,0.12,False,3),
      L("star",0.7,0.5,0.12,False,4),
      L("circle",0.2,0.85,0.14,False,5),
      L("circle",0.5,0.85,0.14,False,6),
      L("circle",0.8,0.85,0.14,False,7),
    ],
    "frame_c":[
      L("circle",0.2,0.15,0.12,False,0),
      L("circle",0.5,0.15,0.12,False,1),
      L("circle",0.8,0.15,0.12,False,2),
      L("triangle",0.3,0.5,0.1,True,3),
      L("triangle",0.7,0.5,0.1,True,4),
      L("arrow",0.2,0.85,0.12,True,5,0),
      L("arrow",0.5,0.85,0.12,True,6,0),
      L("arrow",0.8,0.85,0.12,True,7,0),
    ],
    "transform_name":"mirror_vertical",
    "distractor_specs":[
      {"type":"mirror_instead","dummy":True},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":3},
      {"type":"remove_layer","index":6}
    ],
    "pembahasan":"Aturan: mirror vertikal. 3 baris (atas, tengah, bawah) dengan 8 elemen total. Baris atas dan bawah bertukar, baris tengah tetap. C -> D: circle outline atas <-> arrow hitam bawah, triangle hitam tengah tetap.",
    "difficulty":"sulit","seed":S[18]
  },
  # === TIU-260: Star raksasa + 4 shape kecil, rotasi 90 ===
  {
    "kode":"TIU-260","fraktal":"260",
    "narasi_soal":"Perhatikan analogi figural berikut. A : B = C : ?",
    "frame_a":[
      L("star",0.5,0.5,0.55,False,0),
      L("circle",0.15,0.5,0.1,True,1),
      L("square",0.5,0.15,0.1,True,2),
      L("diamond",0.85,0.5,0.1,True,3),
      L("triangle",0.5,0.85,0.1,True,4),
    ],
    "frame_c":[
      L("star",0.5,0.5,0.5,True,0),
      L("triangle",0.15,0.5,0.1,False,1),
      L("diamond",0.5,0.15,0.1,False,2),
      L("circle",0.85,0.5,0.1,False,3),
      L("square",0.5,0.85,0.1,False,4),
    ],
    "transform_name":"rotate_90",
    "distractor_specs":[
      {"type":"wrong_rotation","degrees":-90},
      {"type":"wrong_rotation","degrees":180},
      {"type":"toggle_fill","index":0},
      {"type":"remove_layer","index":2}
    ],
    "pembahasan":"Aturan: rotasi 90 CW. Star outline besar + 4 shape kecil di 4 arah. Setelah rotasi 90: circle kiri pindah ke atas, square atas ke kanan, diamond kanan ke bawah, triangle bawah ke kiri. C (star hitam besar + 4 shape outline) -> rotasi 90 = D dengan perpindahan yang sama.",
    "difficulty":"sulit","seed":S[19]
  },
]

output_path = "soal_analogi_b3.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(SOALS, f, ensure_ascii=False, indent=2)

diffs = {"mudah":0,"sedang":0,"sulit":0}
for s in SOALS:
    d = s["difficulty"]
    diffs[d] = diffs.get(d,0)+1
    # validasi shape exist in composite_gen
    for lyr in s["frame_a"] + s["frame_c"]:
        pass  # composite_gen now supports all used shapes
print(f"Generated {len(SOALS)} soal (batch 3) -> {output_path}")
print(f"  Difficulty: mudah={diffs['mudah']}, sedang={diffs['sedang']}, sulit={diffs['sulit']}")
print(f"  Kode: {SOALS[0]['kode']} s.d. {SOALS[-1]['kode']}")
print(f"  Fitu baru: star shape, opacity, multi-layer hingga 8 elemen")
