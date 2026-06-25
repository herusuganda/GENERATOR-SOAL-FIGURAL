"""
preview_pinwheel.py
Buat preview HTML dari 1 soal pinwheel untuk verifikasi visual.
"""

import sys
sys.path.insert(0, '.')

from pinwheel_gen import render_pinwheel_svg
from pinwheel_soal_builder import (
    build_grid_3x3, render_grid_svg, generate_distractors,
    shuffle_options, ROW_TRANSFORMS,
)
import random

def preview_one_soal(seed=12345):
    grid, transform_desc, target_pos = build_grid_3x3(seed=seed)
    
    target_row, target_col = target_pos
    rng = random.Random(seed)
    
    other_positions = [(r, c) for r in range(3) for c in range(3) 
                       if (r, c) != target_pos and c > 0]
    second_target = rng.choice(other_positions) if other_positions else None
    
    target_positions = [target_pos]
    if second_target:
        target_positions.append(second_target)
    
    correct_config = grid[target_row][target_col]
    transform_idx = seed % len(ROW_TRANSFORMS)
    transform_func = ROW_TRANSFORMS[transform_idx][0]
    
    distractor_configs = generate_distractors(correct_config, transform_func, rng, n=4)
    correct_svg = render_pinwheel_svg(correct_config)
    opsi, kunci = shuffle_options(correct_svg, correct_config, distractor_configs, seed=seed + 1)
    
    grid_html = render_grid_svg(grid, target_positions)
    
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Preview Soal Pinwheel - Seed {seed}</title>
<style>
body {{ font-family: Arial, sans-serif; background: #f0f0f0; padding: 20px; }}
.container {{ max-width: 900px; margin: auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
h2 {{ color: #333; text-align: center; }}
.soal {{ text-align: center; margin: 20px 0; }}
.narasi {{ font-size: 14px; color: #444; margin-bottom: 15px; font-weight: bold; }}
.options {{ display: flex; gap: 15px; justify-content: center; flex-wrap: wrap; margin-top: 20px; }}
.option {{ width: 120px; height: 120px; border: 2px solid #666; border-radius: 8px; padding: 5px; text-align: center; background: white; }}
.option.correct {{ border-color: #2ecc71; border-width: 3px; background: #e8f8f0; }}
.option-label {{ font-weight: bold; font-size: 16px; margin-bottom: 5px; }}
.info {{ margin-top: 20px; padding: 15px; background: #f8f8f8; border-radius: 8px; font-size: 13px; }}
table {{ border-collapse: collapse; }}
td {{ border: 2px solid #333 !important; }}
</style>
</head>
<body>
<div class="container">
    <h2>Preview Soal Pinwheel (Seed: {seed})</h2>
    <div class="narasi">Carilah dari lima pilihan jawaban di bawah ini untuk melengkapi setiap seri gambar yang diberikan!</div>
    <div class="soal">
        {grid_html}
    </div>
    <div class="options">
"""
    
    for label in ["a", "b", "c", "d", "e"]:
        cls = "option correct" if label == kunci else "option"
        html += f"""
        <div class="{cls}">
            <div class="option-label">({label.upper()})</div>
            {opsi[label]}
        </div>
"""
    
    html += f"""
    </div>
    <div class="info">
        <strong>Transform:</strong> {transform_desc}<br>
        <strong>Target:</strong> baris {target_row+1}, kolom {target_col+1}<br>
        <strong>Kunci:</strong> {kunci.upper()}<br>
        <strong>Correct config:</strong> rot={correct_config['rotation']}°, fills={correct_config['fills']}, style={correct_config.get('style','teardrop')}<br>
        <strong>N petals:</strong> {correct_config['n_petals']}
    </div>
</div>
</body>
</html>"""
    
    return html


if __name__ == "__main__":
    seeds = [12345, 54321, 99999, 77777, 11111]
    for i, seed in enumerate(seeds):
        html = preview_one_soal(seed)
        fname = f"preview_pinwheel_{i+1}.html"
        with open(fname, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Preview {i+1} -> {fname} (seed={seed})")
    print("Selesai! Buka file HTML di browser untuk melihat preview.")
