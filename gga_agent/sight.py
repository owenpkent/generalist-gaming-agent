"""What the skills see: small pictures, things that move, and what moved along with a key press."""
import io

import numpy as np
from PIL import Image

WIDE = 160                 # pictures are shrunk to this width


def small(jpeg):
    """The frame in colour, 160 wide, as height x width x 3."""
    im = Image.open(io.BytesIO(jpeg))
    size = (WIDE, max(1, round(WIDE * im.height / im.width)))
    im.draft("RGB", (size[0] * 2, size[1] * 2))
    return np.asarray(im.convert("RGB").resize(size, Image.BOX), dtype=np.float32)


def apart(a, b):
    """How different two pictures are at each spot: the largest of the three colour differences."""
    return np.abs(a - b).max(axis=2)


def around(a, r):
    """The average over a square of r cells to each side of every spot."""
    n = 2 * r + 1
    c = np.pad(np.pad(a, r, mode="edge").cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    return (c[n:, n:] - c[:-n, n:] - c[n:, :-n] + c[:-n, :-n]) / (n * n)


def blobs(mask, least=3):
    """Connected groups of at least this many marked cells, as (x, y, size), largest first."""
    todo, found = set(zip(*(i.tolist() for i in np.nonzero(mask)))), []
    while todo:
        group = [todo.pop()]
        for y, x in group:
            for n in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1), (y - 1, x - 1), (y - 1, x + 1), (y + 1, x - 1), (y + 1, x + 1)):
                if n in todo:
                    todo.remove(n)
                    group.append(n)
        if len(group) >= least:
            ys, xs = zip(*group)
            found.append((sum(xs) / len(xs), sum(ys) / len(ys), len(group)))
    return sorted(found, key=lambda b: -b[2])


def shifted(a, dx, dy):
    """What each spot will find dx, dy further on. Off the edge counts as very different."""
    h, w = a.shape[:2]
    out = np.full_like(a, 999.0)
    out[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)] = a[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)]
    return out


def moved_along(before, after, d, limit, r=2):
    """For every spot: how much better "this moved some way in direction d" explains the change than "this stayed".
    Returns that gain and the distance that explains it best."""
    stayed = around(apart(before, after), r)
    best, far = np.full(stayed.shape, -999.0, np.float32), np.zeros(stayed.shape, int)
    for s in range(2, limit):
        gain = stayed - around(np.minimum(apart(before, shifted(after, d[0] * s, d[1] * s)), 255), r)
        better = gain > best + 0.5
        best[better], far[better] = gain[better], s
    return best, far
