# PROMPT TEMPLATE: Generate Soal Figural Pattern (untuk AI manapun)

Cara pakai: copy-paste seluruh teks di bawah ini ke AI (Claude, ChatGPT, Gemini, dst),
lalu sesuaikan angka JUMLAH_SOAL dan parameter lain sesuai kebutuhan.
Hasilnya berupa file JSON yang bisa langsung diproses oleh generate_csv.py.

================================================================================
PROMPT (copy mulai dari sini):
================================================================================

Saya butuh kamu membuat data SOAL TES FIGURAL (pattern recognition / TIU CPNS)
dalam format JSON murni — TANPA SVG, TANPA gambar, hanya angka 0/1 yang merepresentasikan
pola. Jangan menulis kode SVG sama sekali, cukup data pola.

## Konsep soal:
Setiap soal terdiri dari 3 "frame" (kotak pola yang membentuk barisan/sequence) dan
5 pilihan jawaban (a-e). Setiap frame/pilihan punya beberapa "baris" (row), tiap baris
punya SATU shape yang diulang 3 kali, dan tiap shape bisa "terisi" (1) atau "kosong" (0).
Pemecah soal harus bisa menemukan pola dari 3 frame, lalu pilih jawaban yang konsisten
melanjutkan pola itu.

## Shape yang tersedia (gunakan HANYA dari daftar ini):
heart, diamond, cross, square, triangle, circle, star, arrow

## Jenis pola yang BOLEH dipakai (variasikan, jangan monoton):
1. Penambahan bertahap dari kiri/kanan (0,0,0 -> 1,0,0 -> 1,1,0 -> dst)
2. Pengurangan bertahap dari kiri/kanan
3. Baris yang selalu konstan (selalu kosong atau selalu penuh di semua frame)
4. Pola berselang-seling (alternating) antar frame ganjil/genap
5. Pola simetris atau cermin antar baris
6. Kombinasi 2 pola sekaligus dalam baris berbeda

## ATURAN WAJIB (sangat penting, supaya soal valid):
- Setiap soal HARUS punya logika pola yang konsisten dan bisa dijelaskan dengan jelas
  di "pembahasan" — jangan membuat pola acak yang tidak punya aturan.
- HANYA SATU dari 5 pilihan (a-e) yang benar-benar konsisten dengan pola; 4 pilihan lain
  harus melanggar pola dengan cara yang jelas (misal: salah 1 baris saja, atau salah jumlah
  terisi), bukan asal acak.
- "kunci_jawaban" wajib salah satu dari: a, b, c, d, e (huruf kecil).
- Variasikan jenis shape antar soal (jangan semua soal pakai shape yang sama).
- Variasikan tingkat "difficulty": campur mudah/sedang/sulit.
- "pembahasan" wajib menjelaskan ATURAN pola per baris secara eksplisit dan kenapa
  4 opsi lain salah secara singkat.

## Format output WAJIB persis seperti ini (array JSON, tanpa teks lain di luar JSON):

```json
[
  {
    "kode": "TIU-201",
    "fraktal": "201",
    "topik": "Figural - Pola Pengisian Simbol",
    "narasi_soal": "Perhatikan pola tiga kotak figural berikut. Manakah kotak ke-4 yang melanjutkan pola tersebut?",
    "frames": [
      {"row1": {"shape": "heart", "cells": [0,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,0]}, "row3": {"shape": "cross", "cells": [1,1,1]}},
      {"row1": {"shape": "heart", "cells": [1,0,0]}, "row2": {"shape": "diamond", "cells": [0,0,0]}, "row3": {"shape": "cross", "cells": [1,1,0]}},
      {"row1": {"shape": "heart", "cells": [1,1,0]}, "row2": {"shape": "diamond", "cells": [0,0,0]}, "row3": {"shape": "cross", "cells": [1,0,0]}}
    ],
    "pilihan": {
      "a": {"row1": {"shape": "heart", "cells": [1,1,1]}, "row2": {"shape": "diamond", "cells": [0,0,0]}, "row3": {"shape": "cross", "cells": [1,0,0]}},
      "b": {"row1": {"shape": "heart", "cells": [1,1,0]}, "row2": {"shape": "diamond", "cells": [0,1,0]}, "row3": {"shape": "cross", "cells": [1,1,1]}},
      "c": {"row1": {"shape": "heart", "cells": [1,1,0]}, "row2": {"shape": "diamond", "cells": [1,0,0]}, "row3": {"shape": "cross", "cells": [1,1,1]}},
      "d": {"row1": {"shape": "heart", "cells": [1,1,0]}, "row2": {"shape": "diamond", "cells": [0,1,0]}, "row3": {"shape": "cross", "cells": [1,1,1]}},
      "e": {"row1": {"shape": "heart", "cells": [1,1,0]}, "row2": {"shape": "diamond", "cells": [0,0,0]}, "row3": {"shape": "cross", "cells": [1,1,1]}}
    },
    "kunci_jawaban": "a",
    "pembahasan": "Baris hati bertambah 1 terisi tiap kotak dari kiri (0->1->2->3). Baris wajik selalu kosong di semua kotak. Baris salib berkurang 1 terisi tiap kotak, sisa di kiri (3->2->1). Kotak ke-4 yang konsisten: hati penuh, wajik kosong, salib 1 terisi di kiri = opsi A. Opsi B,C,D salah karena wajik ikut terisi. Opsi E salah karena hati belum penuh dan salib masih 3 terisi.",
    "difficulty": "sedang",
    "shape_type": "custom-symbol"
  }
]
```

## Catatan penting field:
- "kode" dan "fraktal": nomor urut unik, format bebas tapi konsisten (misal TIU-201, TIU-202, dst)
- "frames": HARUS persis 3 frame (array berisi 3 object)
- Tiap frame/pilihan boleh punya 2 atau 3 "row" (row1, row2, row3) — boleh konsisten 3 baris
  semua, atau divariasikan 2 baris untuk variasi tipe soal
- "cells": array berisi tepat 3 angka, masing-masing HARUS 0 atau 1 (integer, bukan string)
- "shape_type": isi "custom-symbol" jika campur banyak shape berbeda dalam 1 soal,
  atau isi nama shape dominan (misal "triangle") jika 1 soal didominasi 1 jenis shape
- "difficulty": salah satu dari "mudah", "sedang", "sulit"

## TUGAS ANDA SEKARANG:

Buatkan **[JUMLAH_SOAL] soal** sesuai format dan aturan di atas.
Gunakan kode soal berurutan mulai dari **[KODE_AWAL]** (misal TIU-201, TIU-202, ...).
Variasikan jenis pola, shape, dan tingkat kesulitan secara merata.
Output HANYA berupa JSON array yang valid (bisa langsung di-parse oleh `json.loads()`
di Python) — jangan tambahkan teks penjelasan, markdown heading, atau komentar di luar JSON.

================================================================================
(akhir prompt)
================================================================================

## Tips pemakaian:
- Ganti [JUMLAH_SOAL] dengan angka, misal "20 soal" (jangan minta >25-30 sekaligus dalam
  satu kali chat ke AI lain, karena output JSON besar bisa terpotong; lebih aman generate
  bertahap per 20-25 soal lalu gabungkan filenya).
- Ganti [KODE_AWAL] sesuai urutan terakhir yang sudah Anda punya (misal kalau sudah ada
  TIU-101 s.d. TIU-120, mulai lagi dari TIU-121).
- Setelah AI memberi hasil JSON, simpan ke file misal `soal_batch2.json`, lalu jalankan:
    python3 generate_csv.py soal_batch2.json soal_batch2_output.csv square
- Untuk menggabungkan banyak file JSON sebelum di-generate, bisa gabung manual jadi satu
  array besar, atau jalankan generate_csv.py per-file lalu gabungkan CSV hasilnya
  (baris pertama/header cukup sekali).
