import csv
with open('soal_clover_12contoh.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for i, row in enumerate(reader):
        q = row['pertanyaan']
        print(f'=== {row["kode"]} ===')
        print(f'  panjang: {len(q)} chars')
        print(f'  TANYA count: {q.count("TANYA")}')
        print(f'  circle count: {q.count("circle")}')
        print(f'  kunci: {row["kunci_jawaban"]}')
        break
