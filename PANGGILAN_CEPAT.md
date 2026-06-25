# PANDUAN CEPAT GENERATOR SOAL FIGURAL

## 1. Generate 30 Soal Campuran (1 File CSV)

```powershell
python generate_all.py output_campuran.csv
```
Hasil: **8 Overlay + 8 Odd One Out + 7 Analogi + 7 Pola 5 Langkah = 30 soal**
Kode otomatis: TIU-M01 s/d M30

---

## 2. Generate Per Tipe

| Tipe | Perintah |
|---|---|
| **Grid 3x3 Overlay (2 kosong)** | `python generate_grid_3x3_overlay.py 20 output.csv TIU-A 77777` |
| **Odd One Out** | `python generate_odd_one_out.py 20 output.csv TIU-B 77777` |
| **Analogi A:B = C:?** | `python generate_analogi.py 20 output.csv TIU-C 77777` |
| **Pola 5 Langkah** | `python generate_pola_5_langkah.py 20 output.csv TIU-D 77777` |

Format: `python <file.py> <jumlah> <output.csv> <prefix_kode> [seed]`

Ganti **seed** angkanya biar soalnya beda tiap generate:
- `77777` → hasil sama tiap run (testing)
- Ganti angka → hasil random baru

---

## 3. Format Output

Semua file CSV pakai format seragam:

| Kolom | Isi |
|---|---|
| `kode` | TIU-M01, TIU-M02, dst |
| `fraktal` | Nomor urut |
| `topik` | Nama tipe soal |
| `pertanyaan` | Teks soal + SVG(s) |
| `pilihan_a` s/d `pilihan_e` | SVG 400x400 tiap opsi |
| `kunci_jawaban` | a/b/c/d/e |
| `pembahasan` | Penjelasan jawaban |

SVG attributes pake **double quotes** `"` — cocok buat import ke Laravel.

---

## 4. Cara Import ke Platform

CSV langsung siap import via fitur import Laravel platform.
Kolom fieldnames: `kode,fraktal,topik,pertanyaan,pilihan_a,pilihan_b,pilihan_c,pilihan_d,pilihan_e,kunci_jawaban,pembahasan,pattern_atas,pattern_kanan,pattern_bawah,pattern_kiri,difficulty,shape_type`

---

## 5. Sesuaikan Jumlah (Kustom)

Edit file `generate_all.py`, ubah angka di bagian `CONFIG`:

```python
CONFIG = [
    ("Grid 3x3 overlay", "generate_grid_3x3_overlay.py", 8, "TIU-M", 11111),
    ("Odd one out",       "generate_odd_one_out.py",     8, "TIU-M", 22222),
    ("Analogi",           "generate_analogi.py",         7, "TIU-M", 33333),
    ("Pola 5 langkah",    "generate_pola_5_langkah.py",  7, "TIU-M", 44444),
]
```

Ganti `8`, `7` sesuai jumlah yang diinginkan.

---

## 6. Preview (Cek Hasil Sebelum Import)

```powershell
python preview_campuran.py output_campuran.csv preview.html 30
```
Buka `preview.html` di browser untuk lihat tampilan soal.
