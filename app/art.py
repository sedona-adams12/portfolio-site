import random

COLORS = ["#4A1A33", "#8C1D3B", "#A94A60", "#E8A5AE"]

def make_svg(seed):
    """The same seed always produces the same picture."""
    rng = random.Random(seed)
    shapes = []
    for y in range(0, 500, 100):
        for x in range(0, 400, 100):
            turn = rng.choice([0, 90, 180, 270])
            shapes.append(
                f'<path d="M{x} {y}h100a100 100 0 0 1-100 100z" '
                f'fill="{rng.choice(COLORS)}" '
                f'transform="rotate({turn} {x + 50} {y + 50})"/>'
            )
    return ('<svg viewBox="0 0 400 500" role="img" aria-label="Release artwork">'
            + "".join(shapes) + "</svg>")
