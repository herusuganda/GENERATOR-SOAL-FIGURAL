STROKE = "#000000"
STROKE_W = 2.2


def _circle(cx, cy, size):
    r = size / 2
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']


def _square(cx, cy, size):
    half = size / 2
    return [f'<rect x="{cx - half}" y="{cy - half}" width="{size}" height="{size}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']


def _triangle(cx, cy, size):
    h = size * 0.9
    w = size
    return [f'<polygon points="{cx},{cy - h/2} {cx + w/2},{cy + h/2} {cx - w/2},{cy + h/2}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']


def _diamond(cx, cy, size):
    half = size / 2
    return [f'<polygon points="{cx},{cy - half} {cx + half},{cy} {cx},{cy + half} {cx - half},{cy}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']


def _ellipse(cx, cy, size):
    rx = size / 2
    ry = size * 0.35
    return [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']


def _pentagon(cx, cy, size):
    import math
    pts = []
    r = size / 2
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        pts.append(f"{cx + r * math.cos(a)},{cy + r * math.sin(a)}")
    return [f'<polygon points="{" ".join(pts)}" fill="none" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']


def _cross(cx, cy, size):
    half = size / 2
    return [
        f'<line x1="{cx - half}" y1="{cy}" x2="{cx + half}" y2="{cy}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>',
        f'<line x1="{cx}" y1="{cy - half}" x2="{cx}" y2="{cy + half}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>',
    ]


def _line_h(cx, cy, size):
    half = size / 2
    return [f'<line x1="{cx - half}" y1="{cy}" x2="{cx + half}" y2="{cy}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']


def _line_v(cx, cy, size):
    half = size / 2
    return [f'<line x1="{cx}" y1="{cy - half}" x2="{cx}" y2="{cy + half}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>']


def _x_cross(cx, cy, size):
    half = size / 2
    return [
        f'<line x1="{cx - half}" y1="{cy - half}" x2="{cx + half}" y2="{cy + half}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>',
        f'<line x1="{cx + half}" y1="{cy - half}" x2="{cx - half}" y2="{cy + half}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>',
    ]


def _lines_v(cx, cy, size, n=3):
    elems = []
    spacing = size / (n + 1)
    start = cx - size / 2 + spacing
    for i in range(n):
        x = start + i * spacing
        elems.append(f'<line x1="{x}" y1="{cy - size/2}" x2="{x}" y2="{cy + size/2}" stroke="{STROKE}" stroke-width="{STROKE_W}"/>')
    return elems


SHAPE_BUILDERS = {
    "circle": _circle,
    "square": _square,
    "triangle": _triangle,
    "diamond": _diamond,
    "ellipse": _ellipse,
    "pentagon": _pentagon,
    "cross": _cross,
    "line_h": _line_h,
    "line_v": _line_v,
    "x_cross": _x_cross,
    "lines_v": _lines_v,
}

SHAPE_NAMES = list(SHAPE_BUILDERS.keys())


def render_simple_svg(shapes, viewbox=120):
    """shapes: list of shape names to superimpose. Returns SVG string."""
    cx, cy = viewbox / 2, viewbox / 2
    size = viewbox * 0.65
    elems = []
    for s in shapes:
        builder = SHAPE_BUILDERS.get(s)
        if builder:
            elems.extend(builder(cx, cy, size))
    body = "\n".join(elems)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {viewbox} {viewbox}" '
        f'width="100%" height="100%">\n{body}\n</svg>'
    )
