"""Preview untuk campuran semua tipe soal."""
import csv, sys

CSS = """
<style>
* { box-sizing: border-box; }
body { font-family: Arial, sans-serif; background: #f0f2f5; display: flex; flex-direction: column; align-items: center; padding: 20px; margin: 0; }
.soal { background: white; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.08); padding: 25px 20px 20px; margin-bottom: 35px; width: 100%; max-width: 860px; display: flex; flex-direction: column; align-items: center; }
.nomor-soal { font-weight: bold; font-size: 18px; color: #1a3c5e; margin-bottom: 6px; letter-spacing: 1px; }
.topik-soal { font-size: 13px; color: #777; margin-bottom: 12px; }
.pertanyaan-svg { width: 100%; max-width: 1400px; margin-bottom: 24px; }
.pertanyaan-svg svg { display: block; width: 100%; height: auto; }
.opsi { display: flex; gap: 14px; flex-wrap: wrap; justify-content: center; margin-top: 4px; }
.opsi-item { display: flex; flex-direction: column; align-items: center; font-weight: bold; font-size: 14px; color: #222; }
.opsi-item .box { border: 2px solid #888; border-radius: 6px; background: #ffffff; display: flex; align-items: center; justify-content: center; width: 200px; height: 200px; padding: 6px; }
.opsi-item .box svg { display: block; width: 100%; height: 100%; }
.label-opsi { margin-top: 5px; font-size: 15px; }
.kunci-jawaban { margin-top: 14px; font-size: 14px; color: #0b5e2e; background: #eaf5ee; padding: 4px 20px; border-radius: 20px; font-weight: 600; }
</style>
"""

def generate_preview(csv_path, output_html, limit=30):
    with open(csv_path, 'r', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))

    parts = [f'<!DOCTYPE html><html lang="id"><head><meta charset="UTF-8"><title>Preview Campuran</title>{CSS}</head><body>']

    for i, row in enumerate(rows[:limit]):
        q = row['pertanyaan']
        if '\n<svg' in q:
            idx = q.index('\n<svg')
            q_svg = q[idx:]
        else:
            q_svg = q

        parts.append(f'<div class="soal">')
        parts.append(f'<div class="nomor-soal">{row["kode"]}</div>')
        parts.append(f'<div class="topik-soal">{row["topik"]}</div>')
        parts.append(f'<div class="pertanyaan-svg">{q_svg}</div>')
        parts.append('<div class="opsi">')
        for lbl in ["a", "b", "c", "d", "e"]:
            parts.append(
                f'<div class="opsi-item">'
                f'<div class="box">{row["pilihan_" + lbl]}</div>'
                f'<span class="label-opsi">{lbl.upper()}</span>'
                f'</div>'
            )
        parts.append('</div>')
        parts.append(f'<div class="kunci-jawaban">Kunci Jawaban: {row["kunci_jawaban"].upper()}</div>')
        parts.append(f'</div>')

    parts.append('</body></html>')

    with open(output_html, 'w', encoding='utf-8') as f:
        f.write('\n'.join(parts))
    print(f'Preview -> {output_html} ({min(limit, len(rows))} soal)')

if __name__ == '__main__':
    csv_path = sys.argv[1] if len(sys.argv) > 1 else 'output_campuran.csv'
    output_html = sys.argv[2] if len(sys.argv) > 2 else 'preview_campuran.html'
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    generate_preview(csv_path, output_html, limit)
