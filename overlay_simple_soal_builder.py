import random
from overlay_simple_gen import render_simple_svg, SHAPE_NAMES


def pick_pair(rng):
    a = rng.choice(SHAPE_NAMES)
    b = rng.choice([s for s in SHAPE_NAMES if s != a])
    return a, b


def build_overlay_simple_soal(seed=None, target_row=1):
    rng = random.Random(seed)
    used = set()
    rows = []
    for i in range(3):
        while True:
            a, b = pick_pair(rng)
            key = (a, b)
            if key not in used:
                used.add(key)
                break
        rows.append({
            "shape_a": a,
            "shape_b": b,
            "is_target": (i == target_row),
        })
    kunci_a, kunci_b = rows[target_row]["shape_a"], rows[target_row]["shape_b"]
    return {"rows": rows, "kunci_pair": (kunci_a, kunci_b)}


def render_distractors(correct_a, correct_b, rng, n=4):
    dist = []
    candidates = [(a, b) for a in SHAPE_NAMES for b in SHAPE_NAMES if a != b and (a, b) != (correct_a, correct_b)]
    rng.shuffle(candidates)
    for a, b in candidates:
        if len(dist) >= n:
            break
        dist.append(render_simple_svg([a, b]))
    return dist[:n]


def shuffle_5_options(correct_svg, distractors, seed=None):
    rng = random.Random(seed)
    all_svgs = [correct_svg] + distractors
    indices = list(range(5))
    rng.shuffle(indices)
    labels = ["a", "b", "c", "d", "e"]
    kunci = labels[indices.index(0)]
    shuffled = [all_svgs[i] for i in indices]
    opsi = {labels[i]: shuffled[i] for i in range(5)}
    return opsi, kunci
