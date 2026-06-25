import math

STROKE = "#000000"
STROKE_W = 2.2
FILL = "#1a1a1a"
BORDER = "#888"
BORDER_W = 1.5
VB = 200


def _arrow_up(cx, cy, r):
    tip_y = cy - r - 19
    base_y = cy - r + 6.7
    return f'{cx},{tip_y} {cx + 19.55},{base_y} {cx - 19.55},{base_y}'


def _arrow_down(cx, cy, r):
    tip_y = cy + r + 19
    base_y = cy + r - 6.7
    return f'{cx},{tip_y} {cx + 19.55},{base_y} {cx - 19.55},{base_y}'


def _arrow_left(cx, cy, r):
    tip_x = cx - r - 19
    base_x = cx - r + 6.7
    return f'{tip_x},{cy} {base_x},{cy + 19.55} {base_x},{cy - 19.55}'


def _arrow_right(cx, cy, r):
    tip_x = cx + r + 19
    base_x = cx + r - 6.7
    return f'{tip_x},{cy} {base_x},{cy + 19.55} {base_x},{cy - 19.55}'


def generate_clover_svg(arrow=None, viewbox=VB):
    cx, cy = viewbox / 2, viewbox / 2
    r = viewbox * 0.115
    half = viewbox / 2
    d = viewbox * 0.27

    elems = []
    # Border
    m = viewbox * 0.04
    elems.append(
        f'<rect x="{m}" y="{m}" width="{viewbox - 2*m}" height="{viewbox - 2*m}" '
        f'fill="none" stroke="{BORDER}" stroke-width="{BORDER_W}"/>'
    )
    # Cross lines
    elems.append(f'<line x1="{cx}" y1="{half - d}" x2="{cx}" y2="{half + d}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    elems.append(f'<line x1="{half - d}" y1="{cy}" x2="{half + d}" y2="{cy}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    # 4 circles
    for dx, dy in [(0, -d), (0, d), (-d, 0), (d, 0)]:
        elems.append(
            f'<circle cx="{cx + dx}" cy="{cy + dy}" r="{r}" '
            f'fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>'
        )
    # Arrow
    if arrow:
        pts = _arrow_points(cx, cy, r, arrow)
        elems.append(
            f'<polygon points="{pts}" fill="{FILL}" stroke="{FILL}" stroke-width="1"/>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {viewbox} {viewbox}" '
        f'width="100%" height="100%">\n'
        f'{" ".join(elems)}\n</svg>'
    )


def _arrow_points(cx, cy, r, direction):
    if direction == "up":
        return _arrow_up(cx, cy, r)
    elif direction == "down":
        return _arrow_down(cx, cy, r)
    elif direction == "left":
        return _arrow_left(cx, cy, r)
    elif direction == "right":
        return _arrow_right(cx, cy, r)
    return ""


ARROWS = ["up", "down", "left", "right"]
