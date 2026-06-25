import random
from clover_gen import generate_clover_svg, ARROWS


def build_clover_soal(seed=None, target_row=1):
    rng = random.Random(seed)

    arrows = list(ARROWS)
    rng.shuffle(arrows)
    row_arrows = arrows[:3]
    target_dir = row_arrows[target_row]

    rows = []
    for i in range(3):
        rows.append({
            "posisi_panah": row_arrows[i],
            "is_target": (i == target_row),
        })
    return {"rows": rows, "kunci_arah": target_dir}


def render_full_grid_row(arrow_dir, is_target):
    if is_target:
        kol2 = None
    else:
        kol2 = generate_clover_svg(arrow=arrow_dir)
    kol1 = generate_clover_svg(arrow=None)
    kol3 = generate_clover_svg(arrow=None)
    return kol1, kol2, kol3


def render_correct_answer(arrow_dir):
    return generate_clover_svg(arrow=arrow_dir)


def render_distractors(correct_dir, rng, n=4):
    others = [a for a in ARROWS if a != correct_dir]
    rng.shuffle(others)
    dist = []

    for d in others:
        dist.append(generate_clover_svg(arrow=d))
        if len(dist) >= n:
            break

    double_arrow_clover = generate_clover_svg(arrow=correct_dir).replace(
        "</svg>",
        f'<polygon points="173.15,100 129.7,119.55 129.7,80.45" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="1"/>'
        f'<polygon points="26.85,100 70.3,80.45 70.3,119.55" fill="#1a1a1a" stroke="#1a1a1a" stroke-width="1"/>'
        f'</svg>'
    )
    dist.append(double_arrow_clover)

    if len(dist) < n:
        no_arrow = generate_clover_svg(arrow=None)
        dist.append(no_arrow)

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
