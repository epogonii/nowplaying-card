#!/usr/bin/env python3
"""Draws the icon: the README artwork and the animated version of it. The About
page of the preferences draws the same note itself, from the same numbers.

Two notes under one beam, in a single thin line. In motion the heads stay put
like feet and the beam sways over them, to one side and back, with a dip on
every beat.
"""

import math
from pathlib import Path

import cairo
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

# Drawn large and scaled down, so the thin line is smooth.
RENDER = 1024
ICON = 256
# Shown at 128 in the README, drawn at twice that for sharp screens.
FRAME = 256

TILE = (0.97, 0.97, 0.96)
INK = (0.11, 0.11, 0.12)
CORNER = 0.23
# A faint line along the edge, or the tile is lost on a white page.
RIM = 0.008
RIM_ALPHA = 0.10

# Everything below is in parts of the tile.
LINE = 0.034
HEAD = 0.09
# The two stems: where each stands, its top and its foot.
STEMS = ((0.413, 0.297, 0.679), (0.734, 0.226, 0.616))
# How far from its corners the line starts to bend.
BEND = 0.07
STEM_CURVE = 0.36
# How far the beam tilts, in radians, shifts to the side and dips.
TILT = 0.19
SHIFT = 0.06
DIP = 0.022

# Two beats, one to each side.
LOOP_S = 1.12
FPS = 50

# icon.png is shown at 32 on the white pages of extensions.gnome.org, so it is
# dark and the note larger, with the middle of the note in the middle.
SITE_ZOOM = 1.2
SITE_HEAD = 0.095
SITE_MIDDLE = (0.4955, 0.4915)


def rounded_rect(cr, size, radius):
    cr.new_sub_path()
    cr.arc(size - radius, radius, radius, -math.pi / 2, 0)
    cr.arc(size - radius, size - radius, radius, 0, math.pi / 2)
    cr.arc(radius, size - radius, radius, math.pi / 2, math.pi)
    cr.arc(radius, radius, radius, math.pi, 3 * math.pi / 2)
    cr.close_path()


def sway(t):
    """From 1 on one side to -1 on the other, resting a little at each."""
    turn = 2 * math.pi * t
    return math.cos(turn - 0.35 * math.sin(2 * turn))


def dip(t):
    """1 on each of the two beats, down fast and up slowly."""
    turn = 4 * math.pi * t
    return 0.5 + 0.5 * math.cos(turn + 0.4 * (math.cos(turn) - 1))


def bend(cr, corner, end):
    """Rounds the corner on the way from the current point to end."""
    start = cr.get_current_point()
    cr.curve_to(*(p + (c - p) * 2 / 3 for p, c in zip(start, corner)),
                *(p + (c - p) * 2 / 3 for p, c in zip(end, corner)), *end)


def paint(cr, size, t=None, dark=True):
    """t runs from 0 to 1 over the loop; None draws the still icon.png."""
    tile, ink = (INK, TILE) if dark else (TILE, INK)
    head = SITE_HEAD if t is None else HEAD
    cr.scale(size, size)
    rounded_rect(cr, 1, CORNER)
    cr.set_source_rgb(*tile)
    cr.fill_preserve()
    cr.save()
    cr.clip_preserve()
    cr.set_source_rgba(0, 0, 0, RIM_ALPHA)
    cr.set_line_width(2 * RIM)
    cr.stroke()
    cr.restore()
    cr.new_path()
    if t is None:
        cr.translate(0.5, 0.5)
        cr.scale(SITE_ZOOM, SITE_ZOOM)
        cr.translate(-SITE_MIDDLE[0], -SITE_MIDDLE[1])

    side, down = (0, 0) if t is None else (sway(t), dip(t))
    (x1, top1, foot1), (x2, top2, foot2) = STEMS
    # The middle of the beam, and from there to its right end.
    cx = (x1 + x2) / 2 + SHIFT * side
    cy = (top1 + top2) / 2 + DIP * down
    cos, sin = math.cos(TILT * side), math.sin(TILT * side)
    half, rise = (x2 - x1) / 2, (top2 - top1) / 2
    ex, ey = half * cos - rise * sin, half * sin + rise * cos
    left, right = (cx - ex, cy - ey), (cx + ex, cy + ey)

    length = math.hypot(ex, ey)
    dx, dy = ex / length * BEND, ey / length * BEND
    # Where each stem meets its corner, and how far its curve reaches.
    (lx, ly), (rx, ry) = ((x - sin * BEND, y + cos * BEND) for x, y in (left, right))
    reach1 = STEM_CURVE * math.hypot(lx - x1, ly - foot1)
    reach2 = STEM_CURVE * math.hypot(rx - x2, ry - foot2)

    cr.set_source_rgb(*ink)
    cr.set_line_width(LINE)
    cr.move_to(x1, foot1)
    cr.curve_to(x1, foot1 - reach1, lx - sin * reach1, ly + cos * reach1, lx, ly)
    bend(cr, left, (left[0] + dx, left[1] + dy))
    cr.line_to(right[0] - dx, right[1] - dy)
    bend(cr, right, (rx, ry))
    cr.curve_to(rx - sin * reach2, ry + cos * reach2, x2, foot2 - reach2, x2, foot2)
    cr.stroke()

    for x, _, foot in STEMS:
        cr.arc(x + LINE / 2 - head, foot, head, 0, 2 * math.pi)
        cr.fill()


def draw(size, t=None, dark=True):
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, RENDER, RENDER)
    paint(cairo.Context(surface), RENDER, t, dark)
    image = Image.frombuffer("RGBA", (RENDER, RENDER), bytes(surface.get_data()),
                             "raw", "BGRa", 0, 1)
    return image.resize((size, size), Image.LANCZOS)


def main():
    DOCS.mkdir(exist_ok=True)
    draw(ICON).save(DOCS / "icon.png")

    # The light tile for GitHub's dark theme, the dark one for its light theme.
    count = round(LOOP_S * FPS)
    for name, dark in (("equalizer", False), ("equalizer-light", True)):
        frames = [draw(FRAME, n / count, dark) for n in range(count)]
        frames[0].save(
            DOCS / f"{name}.webp",
            save_all=True,
            append_images=frames[1:],
            duration=round(1000 / FPS),
            loop=0,
            lossless=True,
            method=6,
        )

    print(f"wrote icon.png, equalizer.webp and equalizer-light.webp to {DOCS}")


if __name__ == "__main__":
    main()
