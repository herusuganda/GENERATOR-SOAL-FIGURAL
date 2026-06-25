# Panduan Pakai: Generator Soal Figural (Pola Hati/Wajik/Salib, dst)

## Isi paket ini
1. `svg_gen.py` — library yang menggambar SVG dari data pola 0/1 (8 jenis shape didukung).
2. `generate_csv.py` — script utama: baca file JSON soal, ubah jadi CSV siap-import.
3. `soal_pola_contoh.json` — contoh 5 soal (sudah divalidasi & dirender, hasilnya benar).
4. `soal_output_5contoh.csv` — hasil CSV dari 5 soal contoh tadi (format OPSI 1, sudah Anda
   konfirmasi cocok dengan sistem Anda).
5. `PROMPT_TEMPLATE_generate_soal.md` — teks prompt siap-copy untuk minta AI lain
   (ChatGPT/Claude/dst) membuat banyak soal sekaligus dalam format JSON yang kompatibel.

## Alur kerja untuk generate 100+ soal

```
[1] Buka PROMPT_TEMPLATE_generate_soal.md
    -> copy isi prompt, ganti [JUMLAH_SOAL] dan [KODE_AWAL]
    -> paste ke AI manapun (boleh saya lagi, boleh ChatGPT, dst)

[2] AI akan balas dengan JSON array soal (TANPA SVG, hanya angka 0/1)
    -> copy hasil JSON itu, simpan sebagai file misal "soal_batch1.json"

[3] Jalankan di terminal/komputer Anda (butuh Python 3 + pip install cairosvg jika perlu):
    python3 generate_csv.py soal_batch1.json soal_batch1_output.csv square

[4] File "soal_batch1_output.csv" itulah yang di-import ke sistem tryout Anda
    (format sama seperti OPSI 1 yang sudah berhasil sebelumnya).

[5] Ulangi langkah 1-4 untuk batch berikutnya (misal 20-25 soal per batch),
    lanjutkan KODE_AWAL dari nomor terakhir.
```

## Kenapa harus lewat JSON dulu, bukan AI langsung tulis CSV/SVG?

- **Konsistensi visual terjamin**: semua kotak digambar oleh fungsi yang sama
  (`generate_box_svg`), jadi ukuran, warna, posisi selalu rapi & seragam — tidak
  tergantung "mood" AI menulis SVG manual yang bisa beda-beda tiap kali.
- **Ukuran output AI jauh lebih kecil & cepat**: AI cukup menulis angka 0/1, bukan
  ratusan karakter markup SVG per kotak. Untuk 100 soal x 8 kotak, ini menghemat
  AI dari menulis ~800 blok SVG manual (sangat rawan typo/error) menjadi cukup
  800 array angka kecil.
- **Mudah di-validasi otomatis**: script `generate_csv.py` sudah ada pengecekan dasar
  (cek field wajib ada, kunci_jawaban valid a-e, dst) sebelum SVG dibuat — jadi
  kalau AI salah format, ketahuan di awal, bukan setelah di-import ke web Anda.
- **Mudah diperluas**: kalau nanti mau nambah shape baru atau ubah warna, cukup edit
  `svg_gen.py` SATU KALI — otomatis berlaku untuk semua soal lama & baru, tidak perlu
  generate ulang SVG satu-satu.

## Menambah shape baru

Shape yang sudah didukung: `heart, diamond, cross, square, triangle, circle, star, arrow`

Kalau butuh shape lain (misal "hexagon" atau "moon"), kirim ke saya nanti, saya tambahkan
fungsi builder-nya di `svg_gen.py` — sekali ditambah, otomatis bisa dipakai di JSON manapun.

## Mengubah ukuran batch sekali generate AI

AI (termasuk saya) punya batas panjang output per balasan. Untuk JSON 100 soal sekaligus,
ada risiko terpotong di tengah jika diminta dalam 1 kali jalan. Disarankan:
- Per permintaan: 15-25 soal saja
- Lakukan 4-7 kali permintaan untuk capai 100-150 soal
- Gabungkan semua file JSON jadi satu folder, lalu jalankan generate_csv.py per file,
  atau gabungkan dulu jadi 1 array JSON besar sebelum dijalankan sekali.

## Validasi sebelum import ke sistem Anda

Setelap convert ke CSV, cek dulu beberapa baris dengan kode ini (opsional tapi disarankan):

```python
import csv
with open("soal_output.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    print("Jumlah soal:", len(rows))
    for r in rows:
        assert r["kunci_jawaban"] in ["a","b","c","d","e"], f"Kunci invalid: {r['kode']}"
    print("Semua kunci_jawaban valid.")
```
