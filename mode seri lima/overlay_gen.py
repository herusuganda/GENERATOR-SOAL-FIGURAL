"""
overlay_gen.py
Generator soal figural tipe "gabungan 2 objek jadi 1" (meniru soal 14 SKD CPNS):

    [objek_atas]      [objek_atas + objek_bawah   [objek_atas']
    [objek_bawah]  :   digabung jadi 1 bentuk]  =  [objek_bawah']  :  ?

Konsep:
- Setiap "objek dasar" didefinisikan sebagai kumpulan garis (path SVG) dalam frame
  persegi panjang kecil, BUKAN shape tertutup solid seperti di composite_gen.py.
- "Menggabungkan" 2 objek = menumpuk (superimpose) garis-garis kedua objek dalam SATU
  frame yang sama, dengan transformasi posisi supaya pas (objek atas masuk separuh
  atas, objek bawah masuk separuh bawah, lalu kedua garis ditumpuk jadi satu gambar).
- Hasil gabungan otomatis terlihat seperti "garis berhimpitan menyatu" karena memang
  digambar dalam satu kanvas yang sama (efek SVG overlay alami).

Pemakaian dasar:
    from overlay_gen import OBJEK_POOL, render_objek, render_gabungan
    svg_objek = render_objek(OBJEK_POOL["elips_tumpuk"])
    svg_gabungan = render_gabungan(OBJEK_POOL["elips_tumpuk"], OBJEK_POOL["x_kotak"])
"""

STROKE = "#000000"
STROKE_W = 2.2


# ---------------------------------------------------------------------------
# DEFINISI OBJEK DASAR
# Setiap objek = dict berisi "frame" (lebar, tinggi relatif dalam viewbox 200x100)
# dan "paths" = list of SVG path/shape strings yang digambar DI DALAM frame itu.
# Semua koordinat dalam sistem 200 (lebar) x 100 (tinggi) supaya mudah dikombinasi.
# ---------------------------------------------------------------------------

def _ellipse_stack(x=20, y=10, w=160, h=80, n=3):
    """Beberapa elips konsentris/bertumpuk horizontal, meniru objek 'elips_tumpuk'."""
    cx, cy = x + w/2, y + h/2
    rx_max, ry = w/2, h/2
    step = rx_max * 0.13
    elems = []
    for i in range(n):
        r = rx_max - i * step
        elems.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{ry}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


def _diagonal_cross_box(x=20, y=10, w=160, h=80):
    """Kotak dengan dua diagonal X di dalamnya, meniru objek 'x_kotak'."""
    elems = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']
    elems.append(f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y+h}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    elems.append(f'<line x1="{x+w}" y1="{y}" x2="{x}" y2="{y+h}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


def _hexagon_v_lines(x=20, y=10, w=160, h=80):
    """Hexagon (segi enam) dengan garis V di tengah, meniru objek 'hexagon_v'."""
    pts = f"{x+w*0.25},{y} {x+w*0.75},{y} {x+w},{y+h/2} {x+w*0.75},{y+h} {x+w*0.25},{y+h} {x},{y+h/2}"
    elems = [f'<polygon points="{pts}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']
    elems.append(f'<line x1="{x+w*0.5}" y1="{y}" x2="{x+w*0.5}" y2="{y+h*0.45}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    elems.append(f'<line x1="{x+w*0.5}" y1="{y+h*0.45}" x2="{x}" y2="{y+h/2}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    elems.append(f'<line x1="{x+w*0.5}" y1="{y+h*0.45}" x2="{x+w}" y2="{y+h/2}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


def _chevron_v_box(x=20, y=10, w=160, h=80):
    """Kotak dengan bentuk V (chevron) memenuhi bawah, meniru objek 'chevron_box'."""
    elems = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']
    elems.append(f'<polyline points="{x},{y} {x+w/2},{y+h} {x+w},{y}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    elems.append(f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h*0.55}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


def _double_triangle_box(x=20, y=10, w=160, h=80):
    """Kotak berisi 2 segitiga bertumpuk (atas-bawah), objek alternatif untuk variasi."""
    elems = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']
    elems.append(f'<polyline points="{x},{y+h} {x+w/2},{y} {x+w},{y+h}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


def _diamond_lattice(x=20, y=10, w=160, h=80):
    """Kotak dengan diamond di tengah, objek alternatif lain untuk variasi."""
    elems = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']
    cx, cy = x+w/2, y+h/2
    pts = f"{cx},{y} {x+w},{cy} {cx},{y+h} {x},{cy}"
    elems.append(f'<polygon points="{pts}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


def _wave_lines(x=20, y=10, w=160, h=80, n=2):
    """Beberapa garis lengkung (wave) horizontal bertumpuk, variasi objek 'atas'."""
    elems = []
    cy = y + h/2
    for i in range(n):
        offset = (i - (n-1)/2) * (h*0.18)
        path = f"M {x} {cy+offset} Q {x+w/2} {cy+offset-h*0.35} {x+w} {cy+offset}"
        elems.append(f'<path d="{path}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


def _triple_circle_row(x=20, y=10, w=160, h=80, n=3):
    """Beberapa lingkaran kecil sejajar, variasi objek 'atas'."""
    elems = []
    r = h * 0.4
    spacing = w / (n + 1)
    for i in range(n):
        cx = x + spacing * (i + 1)
        cy = y + h/2
        elems.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


def _zigzag_box(x=20, y=10, w=160, h=80):
    """Kotak dengan garis zigzag horizontal di tengah, variasi objek 'bawah'."""
    elems = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']
    cy = y + h/2
    pts = f"{x},{cy} {x+w*0.25},{y+h*0.2} {x+w*0.5},{cy} {x+w*0.75},{y+h*0.8} {x+w},{cy}"
    elems.append(f'<polyline points="{pts}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


def _pentagon_box(x=20, y=10, w=160, h=80):
    """Kotak dengan pentagon di tengah, variasi objek 'bawah'."""
    elems = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']
    cx, cy = x+w/2, y+h/2
    import math
    pts = []
    for i in range(5):
        angle = -math.pi/2 + i * 2*math.pi/5
        pts.append(f"{cx + (w*0.38)*math.cos(angle)},{cy + (h*0.42)*math.sin(angle)}")
    elems.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


OBJEK_POOL = {
    "elips_tumpuk": {"builder": _ellipse_stack, "kind": "atas"},
    "x_kotak": {"builder": _diagonal_cross_box, "kind": "bawah"},
    "hexagon_v": {"builder": _hexagon_v_lines, "kind": "atas"},
    "chevron_box": {"builder": _chevron_v_box, "kind": "bawah"},
    "double_triangle": {"builder": _double_triangle_box, "kind": "bawah"},
    "diamond_lattice": {"builder": _diamond_lattice, "kind": "atas"},
    "wave_lines": {"builder": _wave_lines, "kind": "atas"},
    "triple_circle": {"builder": _triple_circle_row, "kind": "atas"},
    "zigzag_box": {"builder": _zigzag_box, "kind": "bawah"},
    "pentagon_box": {"builder": _pentagon_box, "kind": "bawah"},
}


def render_objek_svg(objek_key, viewbox_w=200, viewbox_h=100):
    """Render satu objek dasar sendirian dalam frame viewbox 200x100."""
    builder = OBJEK_POOL[objek_key]["builder"]
    elems = builder()
    body = "\n".join(elems)
    border = f'<rect x="1" y="1" width="{viewbox_w-2}" height="{viewbox_h-2}" fill="none" stroke="#333" stroke-width="2"/>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {viewbox_w} {viewbox_h}" width="100%" height="100%">\n'
        f'{border}\n{body}\n</svg>'
    )


def render_sel_dua_baris(objek_atas_key, objek_bawah_key, viewbox=200):
    """
    Render SATU SEL berisi 2 objek terpisah (atas & bawah), seperti kolom 1/3 di soal asli.
    Frame total persegi (viewbox x viewbox), dibagi 2 bagian horizontal.
    """
    half = viewbox / 2
    atas_elems = OBJEK_POOL[objek_atas_key]["builder"](x=viewbox*0.15, y=half*0.15, w=viewbox*0.70, h=half*0.70)
    bawah_elems = OBJEK_POOL[objek_bawah_key]["builder"](x=viewbox*0.15, y=half+half*0.15, w=viewbox*0.70, h=half*0.70)
    body = "\n".join(atas_elems + bawah_elems)
    border = f'<rect x="1" y="1" width="{viewbox-2}" height="{viewbox-2}" fill="none" stroke="#333" stroke-width="2"/>'
    divider = f'<line x1="0" y1="{half}" x2="{viewbox}" y2="{half}" stroke="#999" stroke-width="1" stroke-dasharray="4,3"/>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {viewbox} {viewbox}" width="100%" height="100%">\n'
        f'{border}\n{divider}\n{body}\n</svg>'
    )


def render_gabungan(objek_atas_key, objek_bawah_key, viewbox=200, distractor_mode=None,
                     pengganti_atas=None, pengganti_bawah=None):
    """
    Render HASIL GABUNGAN 2 objek jadi satu bentuk superimposed (seperti kolom 2/4
    "jawaban" di soal asli). Kedua objek di-resize supaya MENGISI FRAME PENUH yang
    sama (bukan dibagi atas-bawah), sehingga garis-garisnya saling tumpang tindih
    secara visual -- ini efek "menggabungkan dan menghapus garis berhimpitan".

    distractor_mode: None (gabungan benar) | "wrong_partner" (salah satu objek diganti
                      objek lain yang tidak sesuai pasangannya, pakai pengganti_atas/bawah) |
                      "shifted" (salah satu objek digeser, tidak presisi center) |
                      "single" (hanya 1 objek saja, bukan gabungan) |
                      "resized" (salah satu objek diperbesar/kecilkan secara salah)
    pengganti_atas/pengganti_bawah: key objek pengganti untuk mode "wrong_partner"
    """
    margin_x, margin_y = viewbox*0.12, viewbox*0.20
    w = viewbox - 2*margin_x
    h = viewbox - 2*margin_y

    if distractor_mode == "single":
        elems = OBJEK_POOL[objek_atas_key]["builder"](x=margin_x, y=margin_y, w=w, h=h)
        body = "\n".join(elems)
        return _wrap_svg(body, viewbox)

    if distractor_mode == "wrong_partner":
        if pengganti_atas:
            objek_atas_key = pengganti_atas
        if pengganti_bawah:
            objek_bawah_key = pengganti_bawah

    shift_x = viewbox*0.10 if distractor_mode == "shifted" else 0
    scale_factor = 0.7 if distractor_mode == "resized" else 1.0

    atas_elems = OBJEK_POOL[objek_atas_key]["builder"](x=margin_x, y=margin_y, w=w, h=h)
    bawah_w = w * scale_factor
    bawah_h = h * scale_factor
    bawah_x = margin_x + shift_x + (w - bawah_w) / 2
    bawah_y = margin_y + (h - bawah_h) / 2
    bawah_elems = OBJEK_POOL[objek_bawah_key]["builder"](x=bawah_x, y=bawah_y, w=bawah_w, h=bawah_h)

    body = "\n".join(atas_elems + bawah_elems)
    return _wrap_svg(body, viewbox)


def _wrap_svg(body, viewbox):
    border = f'<rect x="1" y="1" width="{viewbox-2}" height="{viewbox-2}" fill="none" stroke="#333" stroke-width="2"/>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {viewbox} {viewbox}" width="100%" height="100%">\n'
        f'{border}\n{body}\n</svg>'
    )


def render_objek_single(key, x, y, w, h):
    """Render satu objek dalam bounding box (x,y,w,h)."""
    return OBJEK_POOL[key]["builder"](x=x, y=y, w=w, h=h)


def _content_box(key, cx, cy, size):
    """Render objek di tengah (cx,cy) dengan ukuran size. Kembalikan list elemen SVG."""
    margin = size * 0.15
    return OBJEK_POOL[key]["builder"](
        x=cx - size/2 + margin, y=cy - size/2 + margin,
        w=size - 2*margin, h=size - 2*margin
    )


def render_overlay_layout(rows, target_idx, options_svg, cell_m=180, gap_m=8, opt_scale=0.7, opt_gap=12):
    """
    Render 1 soal overlay sebagai SATU SVG dengan:
      - Atas: matriks 3x3 (kolom1=objek_atas, kolom2=objek_bawah, kolom3=gabungan)
      - Salah satu sel bertanda "?"
      - Bawah: 5 opsi A-E horizontal

    rows: list of 3 dict {objek_atas, objek_bawah, is_target}
    target_idx: index baris target (kolom 3 = ?)
    options_svg: list of 5 SVG strings untuk opsi A-E
    cell_m: ukuran tiap sel matriks
    gap_m: jarak antar sel matriks
    opt_scale: rasio ukuran opsi terhadap cell_m
    opt_gap: jarak antar opsi
    """
    m = cell_m
    gm = gap_m
    cols, rows_n = 3, 3

    # Ukuran matriks
    matrix_w = cols * m + (cols - 1) * gm
    matrix_h = rows_n * m + (rows_n - 1) * gm

    # Ukuran opsi
    opt_s = round(m * opt_scale)
    opt_row_w = 5 * opt_s + 4 * opt_gap

    # Total kanvas
    pad = 20
    total_w = max(matrix_w, opt_row_w) + 2 * pad
    label_h = 40
    total_h = pad + matrix_h + label_h + opt_s + pad

    # Geser matriks ke tengah horizontal
    mx = (total_w - matrix_w) / 2
    my = pad

    elems = []

    # --- Matriks 3x3 ---
    for r_idx in range(rows_n):
        atas_key = rows[r_idx]["objek_atas"]
        bawah_key = rows[r_idx]["objek_bawah"]
        is_target = rows[r_idx]["is_target"]

        for c_idx in range(cols):
            x = mx + c_idx * (m + gm)
            y = my + r_idx * (m + gm)
            cx, cy = x + m/2, y + m/2

            if c_idx == 0:
                # Kolom 1: objek atas
                elems.extend(_content_box(atas_key, cx, cy, m))
            elif c_idx == 1:
                # Kolom 2: objek bawah
                elems.extend(_content_box(bawah_key, cx, cy, m))
            else:
                # Kolom 3: gabungan atau ?
                if is_target:
                    # Placeholder ?
                    dash = m * 0.04
                    elems.append(
                        f'<rect x="{x + m*0.08}" y="{y + m*0.08}" '
                        f'width="{m*0.84}" height="{m*0.84}" '
                        f'fill="none" stroke="#888" stroke-width="3" '
                        f'stroke-dasharray="{dash},{dash}"/>'
                    )
                    elems.append(
                        f'<text x="{cx}" y="{cy + m*0.06}" font-size="{m*0.40}" '
                        f'text-anchor="middle" fill="#aaa" font-weight="bold">?</text>'
                    )
                else:
                    # Gabungan: superimpose kedua objek
                    mg = m * 0.12
                    ob_size = m - 2*mg
                    elems.extend(OBJEK_POOL[atas_key]["builder"](
                        x=x + mg, y=y + mg, w=ob_size, h=ob_size
                    ))
                    elems.extend(OBJEK_POOL[bawah_key]["builder"](
                        x=x + mg, y=y + mg, w=ob_size, h=ob_size
                    ))

            # Border sel
            elems.append(
                f'<rect x="{x}" y="{y}" width="{m}" height="{m}" '
                f'fill="none" stroke="#333" stroke-width="2"/>'
            )

    # --- Label "Pilihan" ---
    label_y = my + matrix_h + 10
    elems.append(
        f'<text x="{total_w/2}" y="{label_y}" font-size="22" '
        f'text-anchor="middle" fill="#000" font-weight="bold">PILIHAN:</text>'
    )

    # --- 5 Opsi A-E horizontal ---
    opt_y = label_y + label_h - 20
    opt_start_x = (total_w - opt_row_w) / 2
    for i in range(5):
        ox = opt_start_x + i * (opt_s + opt_gap)

        # Ekstrak isi <svg>...</svg>
        svg = options_svg[i]
        start = svg.index(">") + 1
        end = svg.rindex("</svg>")
        inner = svg[start:end]

        # Tempatkan dalam posisi opsi
        elems.append(f'<g transform="translate({ox},{opt_y})">')
        elems.append(
            f'<rect x="0" y="0" width="{opt_s}" height="{opt_s}" '
            f'fill="none" stroke="#333" stroke-width="2"/>'
        )

        # Skalakan inner content agar muat dalam opt_s
        # (inner SVG biasanya viewBox 400x400 atau 200x200, kita scale ke opt_s)
        elems.append(f'<g transform="translate({opt_s*0.05},{opt_s*0.05}) scale({opt_s*0.9/400})">')
        elems.append(inner)
        elems.append('</g>')

        # Label A/B/C/D/E
        label = chr(65 + i)  # A,B,C,D,E
        elems.append(
            f'<text x="{opt_s/2}" y="{opt_s + 16}" font-size="14" '
            f'text-anchor="middle" fill="#333" font-weight="bold">{label}</text>'
        )
        elems.append('</g>')

    body = "\n".join(elems)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w} {total_h}" width="100%" height="100%">\n'
        f'{body}\n</svg>'
    )
