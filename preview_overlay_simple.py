"""Generate HTML preview for overlay simple soal."""
import csv
import sys

CSS = """
<style>
* { box-sizing: border-box; }
body { font-family: Arial, sans-serif; background: #f0f2f5; display: flex; flex-direction: column; align-items: center; padding: 20px; margin: 0; }
.soal { background: white; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.08); padding: 25px 20px 20px; margin-bottom: 35px; width: 100%; max-width: 720px; display: flex; flex-direction: column; align-items: center; }
.nomor-soal { font-weight: bold; font-size: 18px; color: #1a3c5e; margin-bottom: 18px; letter-spacing: 1px; }
.matriks { display: grid; grid-template-columns: repeat(3, 120px); grid-template-rows: repeat(3, 120px); gap: 10px; margin-bottom: 28px; }
.matriks .cell { border: 1.5px solid #888; border-radius: 4px; background: #ffffff; display: flex; align-items: center; justify-content: center; }
.matriks .cell svg { display: block; width: 120px; height: 120px; }
.opsi { display: flex; gap: 14px; flex-wrap: wrap; justify-content: center; margin-top: 4px; }
.opsi-item { display: flex; flex-direction: column; align-items: center; font-weight: bold; font-size: 14px; color: #222; }
.opsi-item .box { border: 1.5px solid #888; border-radius: 4px; background: #ffffff; display: flex; align-items: center; justify-content: center; width: 80px; height: 80px; }
.opsi-item .box svg { display: block; width: 80px; height: 80px; }
.label-opsi { margin-top: 5px; }
.kunci-jawaban { margin-top: 14px; font-size: 14px; color: #0b5e2e; background: #eaf5ee; padding: 4px 16px; border-radius: 20px; font-weight: 600; }
</style>
"""

def generate_preview(csv_path, output_html, limit=5):
    with open(csv_path, 'r', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))

    parts = [f'<!DOCTYPE html><html lang="id"><head><meta charset="UTF-8"><title>Preview Overlay Simple</title>{CSS}</head><body>']

    for i, row in enumerate(rows[:limit]):
        q = row['pertanyaan']
        parts.append(f'<div class="soal">')
        parts.append(f'<div class="nomor-soal">{row["kode"]} (Overlay Shape)</div>')
        parts.append(q)
        parts.append(f'<div class="kunci-jawaban">Kunci Jawaban: {row["kunci_jawaban"].upper()}</div>')
        parts.append(f'</div>')

    parts.append('</body></html>')

    with open(output_html, 'w', encoding='utf-8') as f:
        f.write('\n'.join(parts))
    print(f'Preview -> {output_html} ({min(limit, len(rows))} soal)')


if __name__ == '__main__':
    csv_path = sys.argv[1] if len(sys.argv) > 1 else 'output_overlay_simple_20.csv'
    output_html = sys.argv[2] if len(sys.argv) > 2 else 'preview_overlay_simple.html'
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    generate_preview(csv_path, output_html, limit)
