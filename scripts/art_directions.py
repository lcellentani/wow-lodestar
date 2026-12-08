"""Art pass 1 (notes/spec-art-threat-pin.md, step 2): draw three threat pin directions and
composite them at true on-screen size onto the P65 screenshots.

Every direction is built as the game would build it: layers of grey textures (shade in the
color channels, shape in alpha) multiplied by a vertex color, so each can ship as tinted
white or grey files (P46, Pins.lua). Sizes are screen pixels on the user's setup at minimum
zoom: 1 UI unit = 1.8 px (P65).

Needs Pillow (local tooling only). Writes PNGs into <outdir>.

Round 1: the three first directions (A coin, B ink skull, C quiet plate). Round 2: four
refinements of C after the user picked it. Round 3 (default): C1 on a dark blue plate, a rounded
square, and the inverse (color in the plate). Round 4 (default): the skull alone (outline,
halo, painted), D1 as the reference. Round 5: E3 with three new skull shapes.
Round 6: S2's head on today's square jaw.
Round 7: T1 with wider tooth gaps and a rounder dome.
Round 8: closer to the skull raid marker's style (P67).
Round 9: a bone-white skull with the fit color around it; trapezoid jaws.
Round 10: round 8's skull with a flared jaw, white with the color around it.
Round 11: stained bone with a 1 px dark, not black, outline; a subtler flare.
Round 12 (default): G4 with painted depth (orbits, cheeks), and large close-ups.

Usage: python scripts/art_directions.py <screenshots/p65> <outdir> [--round=1..12]
"""
import json
import math
import os
import subprocess
import sys

from PIL import Image, ImageChops, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
UI = 1.8   # screen pixels per UI unit (P65)
SS = 6     # supersamples per axis

# GetQuestDifficultyColor, as measured on the P65 screenshots (and P8).
CLIENT = {"red": (1.0, 0.1, 0.1), "orange": (1.0, 0.49, 0.23), "yellow": (1.0, 0.82, 0.0),
          "green": (0.25, 0.75, 0.25), "grey": (0.49, 0.49, 0.49)}
# A warmer, duller palette of Lodestar's own (direction B only).
MUTED = {"red": (0.82, 0.2, 0.13), "orange": (0.9, 0.5, 0.2), "yellow": (0.93, 0.76, 0.24),
         "green": (0.38, 0.68, 0.26), "grey": (0.62, 0.6, 0.56)}
FIT_ORDER = ["grey", "green", "yellow", "orange", "red"]
INK = (0.16, 0.11, 0.06)
PLATE = (0.15, 0.11, 0.07)


# Shapes in unit coordinates (x, y from 0 to 1, y down).

def wobble_disc(seed):
    """A disc whose edge wanders by about 2% of the radius: worn, not machined."""
    def shape(x, y):
        dx, dy = x - 0.5, y - 0.5
        a = math.atan2(dy, dx)
        r = 0.5 * (1 + 0.018 * math.sin(3 * a + seed) + 0.012 * math.sin(7 * a + 2 * seed)) / 1.03
        return dx * dx + dy * dy <= r * r
    return shape


def skull_parts(x, y):
    """The skull of the 2026-11-07 mockups (scripts/make_marker_art.py): (silhouette, hole)."""
    sx = (x * 64 - 32) / 3.6
    sy = (y * 64 - 32) / 3.6 - 1
    ax = abs(sx)
    if sy <= -1:
        inside = sx ** 2 + (sy + 1) ** 2 <= 8 ** 2
    elif sy <= 2:
        inside = ax <= 8
    elif sy <= 4:
        inside = ax <= 8 - (sy - 2) * 1.5
    else:
        inside = sy <= 7 and ax <= 5
    if not inside:
        return False, False
    eyes = (ax - 3.2) ** 2 + (sy + 0.5) ** 2 <= 2.2 ** 2
    teeth = 4.5 <= sy and min(abs(sx + 2.5), ax, abs(sx - 2.5)) <= 0.55
    return True, eyes or teeth


def skull(x, y):
    s, h = skull_parts(x, y)
    return s and not h


def skull_solid(x, y):
    return skull_parts(x, y)[0]


def mask(shape, w, h=None, ss=SS):
    """Supersampled coverage of a shape as an 'L' image of w x h pixels (sizes may be float)."""
    h = h or w
    W, H = max(1, round(w * ss)), max(1, round(h * ss))
    im = Image.new("L", (W, H))
    px = im.load()
    for j in range(H):
        for i in range(W):
            if shape((i + 0.5) / W, (j + 0.5) / H):
                px[i, j] = 255
    return im


def down(im, w, h=None):
    return im.resize((max(1, round(w)), max(1, round(h or w))), Image.BOX)


# Layers: an RGBA image of the pin's box, composited bottom to top.

class Pin:
    def __init__(self, box):
        self.box = box  # canvas size in px (square); the pin's center is the box's center
        self.im = Image.new("RGBA", (box, box), (0, 0, 0, 0))

    def layer(self, alpha, color, shade=None, opacity=1.0, dx=0.0, dy=0.0):
        """alpha: 'L' image no larger than the box, centered (+dx, dy). shade: 'L' multiplier."""
        w, h = alpha.size
        rgb = Image.new("RGB", (w, h), tuple(round(c * 255) for c in color))
        if shade is not None:
            rgb = ImageChops.multiply(rgb, Image.merge("RGB", [shade.resize((w, h))] * 3))
        if opacity < 1:
            alpha = alpha.point(lambda v: round(v * opacity))
        tile = Image.new("RGBA", (self.box, self.box), (0, 0, 0, 0))
        rgba = rgb.copy()
        rgba.putalpha(alpha)
        tile.paste(rgba, (round((self.box - w) / 2 + dx), round((self.box - h) / 2 + dy)))
        self.im = Image.alpha_composite(self.im, tile)


def vgrad(size, top, bottom, ss=1):
    """Vertical 'L' gradient: top to bottom brightness (0-1)."""
    g = Image.linear_gradient("L").resize((size, size))
    return g.point(lambda v: round(255 * (top + (bottom - top) * v / 255)))


def bevel(size, light, dark):
    """Diagonal light from the top left."""
    g = Image.linear_gradient("L").rotate(45, expand=True, fillcolor=128)
    w = g.size[0]
    g = g.crop(((w - 256) // 2, (w - 256) // 2, (w + 256) // 2, (w + 256) // 2)).resize((size, size))
    return g.point(lambda v: round(255 * (light + (dark - light) * v / 255)))


def shadow(alpha_big, box, blur, opacity):
    """A soft shadow from a full-res alpha placed in the box."""
    im = Image.new("L", (box, box))
    w, h = alpha_big.size
    im.paste(alpha_big, ((box - w) // 2, (box - h) // 2))
    return im.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: round(v * opacity))


_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


# Direction A, "Coin": a shaded fit-colored disc with a dark skull, like the quest "?".
# Client colors, one size on both maps (Blizzard's icons do not grow, P65).

def coin(fit, big):
    d = 19 * UI                     # 34 px, the "?"'s visible size
    box = round(d + 16)
    p = Pin(box)
    sil = cached(("coin-sil", d), lambda: down(mask(wobble_disc(1.3), d), d))
    p.layer(shadow(sil, box, 2.2, 0.55), (0, 0, 0), dy=1.5)
    p.layer(sil, INK)
    o = 2.4
    face = cached(("coin-face", d), lambda: down(mask(wobble_disc(1.3), d - 2 * o), d - 2 * o))
    p.layer(face, CLIENT[fit], shade=vgrad(64, 1.0, 0.6))
    gloss = cached(("coin-gloss", d), lambda: down(mask(lambda x, y: (x - .5) ** 2 / .16 + (y - .3) ** 2 / .045 <= 1,
                                                        d - 2 * o), d - 2 * o))
    gl = ImageChops.multiply(gloss, vgrad(gloss.size[0], 0.45, 0.0))
    p.layer(gl, (1, 1, 1), dy=-1)
    sk = cached(("coin-skull", d), lambda: down(mask(skull, d * 0.58), d * 0.58))
    p.layer(sk, INK, opacity=0.92, dy=0.5)
    return p.im


# Direction B, "Ink skull": no disc. A shaded skull straight on the parchment, dark ink outline
# and soft shadow. Lodestar's own muted palette. One size on both maps.

def ink(fit, big):
    s = 17 * UI                     # 31 px box, the skull's visible art about 26 px wide
    box = round(s + 16)
    p = Pin(box)

    def outline():
        m = mask(skull_solid, s)
        m = m.filter(ImageFilter.MaxFilter(2 * round(1.6 * SS) + 1))
        return down(m, s)
    out = cached(("ink-out", s), outline)
    p.layer(shadow(out, box, 2.0, 0.6), (0, 0, 0), dy=1.5)
    p.layer(out, INK)
    body = cached(("ink-body", s), lambda: down(mask(skull, s), s))
    p.layer(body, MUTED[fit], shade=vgrad(64, 1.0, 0.62))
    return p.im


# Direction C, "Quiet plate": today's dark plate, beveled and worn, a little smaller.
# Client colors. Grows on the maximized map as today; grey and green are smaller and fainter.

def plate(fit, big):
    d = (22 if big else 18) * UI    # 40 px maximized, 32 px small (today: 54 and 40)
    quiet = fit in ("grey", "green")
    if quiet:
        d *= 0.8
    box = round(d + 20)
    p = Pin(box)
    sil = cached(("plate-sil", d), lambda: down(mask(wobble_disc(0.4), d + 2), d + 2))
    p.layer(shadow(sil, box, 2.6, 0.6), (0, 0, 0), dy=1.5)
    p.layer(sil, INK)
    rim = cached(("plate-rim", d), lambda: down(mask(wobble_disc(0.4), d), d))
    p.layer(rim, CLIENT[fit], shade=bevel(64, 1.0, 0.5))
    e = d * 0.12
    inner = cached(("plate-in", d), lambda: down(mask(wobble_disc(2.0), d - 2 * e), d - 2 * e))
    p.layer(inner, PLATE, shade=vgrad(64, 0.7, 1.0))
    sk = cached(("plate-skull", d), lambda: down(mask(skull, d * 0.6), d * 0.6))
    p.layer(sk, CLIENT[fit], shade=vgrad(64, 1.0, 0.68), dy=0.3)
    if quiet:
        a = p.im.getchannel("A").point(lambda v: round(v * 0.72))
        p.im.putalpha(a)
    return p.im


# Round 2: C refined after the user's pick (2026-12-07). The border is drawn as rings, as the
# tooltip's frame (dark outer line, a light line, a black inner line), so a translucent plate
# shows the map and not the layers under it. More dark plate around a smaller skull, one size
# for all five fit colors.

BONE = (0.96, 0.83, 0.66)        # the tooltip frame's light line (screenshot 2026-12-02 194556)
TT_NAVY = (0.094, 0.082, 0.16)   # the tooltip's background, (24, 21, 41)


def ring(d, inner, seed):
    """Alpha of a ring: a disc of d px minus a centered disc of inner px, same wobble."""
    outer = down(mask(wobble_disc(seed), d), d)
    hole = down(mask(wobble_disc(seed), inner), inner)
    pad = Image.new("L", outer.size)
    pad.paste(hole, ((outer.size[0] - hole.size[0]) // 2, (outer.size[1] - hole.size[1]) // 2))
    return ImageChops.subtract(outer, pad)


def radial(size, center, edge):
    g = Image.radial_gradient("L").resize((size, size))
    return g.point(lambda v: round(255 * min(1, center + (edge - center) * min(1, v / 181))))


def plate2(rim_color, plate_color, plate_alpha, vignette=False):
    def draw(fit, big):
        d = (22 if big else 18) * UI           # 40 / 32 px, as round 1's C
        k = 1.15 if big else 1.0
        line, rim_w = 0.8 * k, 1.8 * k          # dark lines and the rim, in px
        box = round(d + 20)
        p = Pin(box)
        seed = 0.4
        sil = cached(("p2-sil", d), lambda: down(mask(wobble_disc(seed), d), d))
        d_rim, d_line, d_plate = d - 2 * line, d - 2 * (line + rim_w), d - 2 * (2 * line + rim_w)
        plate_m = cached(("p2-plate", d), lambda: down(mask(wobble_disc(seed), d_plate), d_plate))
        # Shadow outside the plate only, so a translucent plate shows the map, not the shadow.
        sh = shadow(sil, box, 2.6, 0.6)
        hole = Image.new("L", (box, box))
        hole.paste(plate_m, ((box - plate_m.size[0]) // 2, (box - plate_m.size[1]) // 2))
        p.layer(ImageChops.subtract(sh, hole), (0, 0, 0), dy=1.5)
        p.layer(cached(("p2-r0", d), lambda: ring(d, d_rim, seed)), INK)
        rc = CLIENT[fit] if rim_color == "fit" else rim_color
        p.layer(cached(("p2-r1", d), lambda: ring(d_rim, d_line, seed)), rc, shade=bevel(64, 1.0, 0.55))
        p.layer(cached(("p2-r2", d), lambda: ring(d_line, d_plate, seed)), (0.02, 0.015, 0.01))
        shade = radial(64, 1.0, 0.45) if vignette else vgrad(64, 0.7, 1.0)
        p.layer(plate_m, plate_color, shade=shade, opacity=plate_alpha)
        s = d * 0.52
        sk = cached(("p2-skull", d), lambda: down(mask(skull, s), s))
        p.layer(sk, CLIENT[fit], shade=vgrad(64, 1.0, 0.7), dy=0.3)
        return p.im
    return draw


def today(fit, big):
    """Today's pin (Pins.xml): shadow, fit-colored edge disc, dark plate, skull."""
    disc_ui, plate_ui, skull_ui = (30, 24, 20) if big else (22, 18, 14)
    d, pl, s = disc_ui * UI, plate_ui * UI, skull_ui * UI
    box = round(d + 30)
    p = Pin(box)
    sil = cached(("t-sil", d), lambda: down(mask(lambda x, y: (x - .5) ** 2 + (y - .5) ** 2 <= .25, d), d))
    p.layer(shadow(sil, box, 5 * UI / 1.8, 0.75), (0, 0, 0), dy=1.5)
    p.layer(sil, CLIENT[fit])
    p.layer(cached(("t-pl", pl), lambda: down(mask(lambda x, y: (x - .5) ** 2 + (y - .5) ** 2 <= .25, pl), pl)),
            (0.1, 0.08, 0.05))
    p.layer(cached(("t-sk", s), lambda: down(mask(skull, s), s)), CLIENT[fit])
    return p.im


# Round 3 (2026-12-07): no translucency. C1's same-color rim and skull on a dark blue plate,
# then the user's two ideas: a rounded square, and the color moved to the plate with a
# neutral (navy) rim and skull. Shapes are drawn as insets of one outline, so every layer of
# a pin shares one worn edge.

BLUE = (0.09, 0.11, 0.21)        # the dark blue plate
NAVY_RIM = (0.22, 0.27, 0.46)    # the inverse variant's rim, beveled darker
NAVY_INK = (0.07, 0.08, 0.17)    # the inverse variant's skull
SQUARE = 0.92                    # a rounded square this much the disc's size has the same area
CORNER = 0.3                     # corner radius, of the square's side


def outline(kind, d, inset, seed):
    """Unit shape for a d px box: the pin outline, shrunk by inset px."""
    def inside(x, y):
        px, py = (x - 0.5) * d, (y - 0.5) * d
        a = math.atan2(py, px)
        wob = (0.018 * math.sin(3 * a + seed) + 0.012 * math.sin(7 * a + 2 * seed)) * d / 2
        if kind == "disc":
            dist = math.hypot(px, py) - d / 2 / 1.03
        else:
            h, rc = d * SQUARE / 2, d * SQUARE * CORNER
            qx, qy = abs(px) - (h - rc), abs(py) - (h - rc)
            dist = math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0) - rc
            wob *= 0.4   # straight sides show wobble as bumps: keep it faint
        return dist - wob <= -inset
    return inside


def plate3(kind, inverse):
    def draw(fit, big):
        d = (22 if big else 18) * UI
        k = 1.15 if big else 1.0
        line, rim_w = 0.8 * k, 1.8 * k
        box = round(d + 20)
        p = Pin(box)
        seed = 0.4

        def shape(inset):
            return cached(("p3", kind, d, inset), lambda: down(mask(outline(kind, d, inset, seed), d), d))
        p.layer(shadow(shape(0), box, 2.6, 0.6), (0, 0, 0), dy=1.5)
        p.layer(shape(0), INK)
        if inverse:
            p.layer(shape(line), NAVY_RIM, shade=bevel(64, 1.0, 0.5))
            p.layer(shape(line + rim_w), CLIENT[fit], shade=vgrad(64, 1.0, 0.62))
            s = d * 0.56
            p.layer(cached(("p3-sk", s), lambda: down(mask(skull, s), s)), NAVY_INK, dy=0.3)
        else:
            p.layer(shape(line), CLIENT[fit], shade=bevel(64, 1.0, 0.55))
            p.layer(shape(line + rim_w), (0.02, 0.015, 0.01))
            p.layer(shape(2 * line + rim_w), BLUE, shade=vgrad(64, 0.75, 1.0))
            s = d * 0.52
            p.layer(cached(("p3-sk", s), lambda: down(mask(skull, s), s)), CLIENT[fit],
                    shade=vgrad(64, 1.0, 0.7), dy=0.3)
        return p.im
    return draw


# Round 4 (2026-12-07): the skull alone, as the native map icons (portal ring, city house) are
# painted objects with a thin dark outline and no plate. Client colors.
#
# Round 5 (2026-12-07): E3 picked; three more organic skull shapes. Each is built from signed
# distances (negative inside) in u, v from -1 to 1, v down, smoothly joined so the outline
# flows: a shape returns (solid, hole) like skull_parts.

def ellipse(u, v, cx, cy, rx, ry):
    return (math.hypot((u - cx) / rx, (v - cy) / ry) - 1) * min(rx, ry)


def rbox(u, v, cx, cy, hx, hy, r):
    qx, qy = abs(u - cx) - (hx - r), abs(v - cy) - (hy - r)
    return math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0) - r


def smin(a, b, k):
    h = max(k - abs(a - b), 0) / k
    return min(a, b) - h * h * k / 4


def nose(u, v, top, bottom, half):
    """A nose cavity: a point at the top, widening down."""
    return top <= v <= bottom and abs(u) <= half * (v - top) / (bottom - top) + 0.015


def gaps(u, v, xs, top, bottom, w):
    return top <= v <= bottom and min(abs(u - x) for x in xs) <= w


def s1_soft(x, y):
    u, v = (x - 0.5) * 2, (y - 0.5) * 2
    d = smin(ellipse(u, v, 0, -0.22, 0.86, 0.72), rbox(u, v, 0, 0.25, 0.64, 0.36, 0.26), 0.25)
    d = smin(d, rbox(u, v, 0, 0.64, 0.44, 0.27, 0.2), 0.18)
    if d > 0:
        return False, False
    eyes = ellipse(abs(u), v, 0.36, 0.06, 0.25, 0.23) <= 0
    hole = eyes or nose(u, v, 0.24, 0.44, 0.1) or gaps(u, v, (-0.2, 0, 0.2), 0.66, 0.9, 0.045)
    return True, hole


def s2_classic(x, y):
    u, v = (x - 0.5) * 2, (y - 0.5) * 2
    head = smin(ellipse(u, v, 0, -0.22, 0.84, 0.74), rbox(u, v, 0, 0.2, 0.68, 0.26, 0.2), 0.2)
    temples = ellipse(abs(u), v, 0.98, 0.08, 0.24, 0.2)        # hollow temples
    head = max(head, -temples)
    teeth = rbox(u, v, 0, 0.52, 0.42, 0.13, 0.06)
    jaw = rbox(u, v, 0, 0.76, 0.44, 0.15, 0.12)
    d = min(smin(head, teeth, 0.12), jaw)
    if d > 0:
        return False, False
    au = abs(u)
    brow = -0.2 + 0.2 * (1 - au / 0.62)                       # flat top, sloping to the nose
    eyes = ellipse(au, v, 0.35, 0.05, 0.26, 0.25) <= 0 and v >= brow
    line = 0.62 <= v <= 0.66 and au <= 0.44                     # between upper and lower teeth
    hole = eyes or nose(u, v, 0.22, 0.4, 0.1) or line or         gaps(u, v, (-0.21, 0, 0.21), 0.42, 0.62, 0.04) or gaps(u, v, (-0.21, 0, 0.21), 0.66, 0.84, 0.04)
    return True, hole


def s3_grim(x, y):
    u, v = (x - 0.5) * 2, (y - 0.5) * 2
    head = ellipse(u, v, 0, -0.24, 0.86, 0.7)
    # The face narrows toward the chin: a box whose half width shrinks with v.
    half = 0.66 - 0.28 * max(0, (v - 0.1) / 0.8)
    face = max(abs(u) - half, abs(v - 0.45) - 0.45) if -0.2 <= v <= 0.9 else 1
    d = smin(head, face, 0.22)
    if d > 0:
        return False, False
    au = abs(u)
    brow = -0.12 + 0.26 * (1 - au / 0.62)                       # heavy, angled down to the nose
    eyes = ellipse(au, v, 0.33, 0.12, 0.26, 0.26) <= 0 and v >= brow
    hole = eyes or gaps(u, v, (-0.27, -0.09, 0.09, 0.27), 0.58, 0.88, 0.04)
    return True, hole


# Round 6 (2026-12-07): the user keeps S2's silhouette and eyes but finds its nose and mouth
# too busy at 24 px, and S1 / S3 read as drops or bulbs (they taper). Today's square jaw with
# three clean tooth gaps gives the icon its character: S2's head on today's mouth.

def t_shape(nose_on, wide):
    cheek, jaw_half = (0.74, 0.56) if wide else (0.68, 0.5)

    def parts(x, y):
        u, v = (x - 0.5) * 2, (y - 0.5) * 2
        head = smin(ellipse(u, v, 0, -0.22, 0.84, 0.74), rbox(u, v, 0, 0.2, cheek, 0.26, 0.2), 0.2)
        head = max(head, -ellipse(abs(u), v, 0.98 + (cheek - 0.68), 0.08, 0.24, 0.2))
        jaw = rbox(u, v, 0, 0.66, jaw_half, 0.24, 0.08)            # square, as today's
        d = smin(head, jaw, 0.1)
        if d > 0:
            return False, False
        au = abs(u)
        brow = -0.2 + 0.2 * (1 - au / 0.62)
        eyes = ellipse(au, v, 0.35, 0.05, 0.26, 0.25) <= 0 and v >= brow
        teeth = gaps(u, v, (-0.19, 0, 0.19), 0.6, 0.9, 0.055)
        return True, eyes or teeth or (nose_on and nose(u, v, 0.24, 0.4, 0.08))
    return parts


# Round 7 (2026-12-07): T1 tweaked by the user: more space between the tooth gaps, and an
# exaggerated round dome so the outline reads as a skull, not a drop.

def u_shape(rx, ry, cy, cheek, jaw_half, gap_x):
    def parts(x, y):
        u, v = (x - 0.5) * 2, (y - 0.5) * 2
        head = smin(ellipse(u, v, 0, cy, rx, ry), rbox(u, v, 0, 0.2, cheek, 0.26, 0.2), 0.2)
        # Smooth cut: a hard one leaves spikes where a big dome meets the temples.
        head = -smin(-head, ellipse(abs(u), v, max(0.98, rx) + (cheek - 0.68), 0.08, 0.24, 0.2), 0.12)
        jaw = rbox(u, v, 0, 0.66, jaw_half, 0.24, 0.08)
        d = smin(head, jaw, 0.1)
        if d > 0:
            return False, False
        au = abs(u)
        brow = -0.2 + 0.2 * (1 - au / 0.62)
        eyes = ellipse(au, v, 0.35, 0.05, 0.26, 0.25) <= 0 and v >= brow
        teeth = gaps(u, v, (-gap_x, 0, gap_x), 0.6, 0.9, 0.055)
        return True, eyes or teeth
    return parts


# Round 8 (2026-12-07): closer to the game's skull raid marker (P67), in style only: a broad
# dome, cheekbones jutting out at nose level, a sharp step in to a square jaw with three gaps
# open at the bottom, big slanted eye sockets, an inverted-V nose; painted in light and dark
# planes, with a cool violet edge. Original shapes; nothing traced.

def r_shape(x, y):
    u, v = (x - 0.5) * 2, (y - 0.5) * 2
    dome = ellipse(u, v, 0, -0.2, 0.95, 0.76)
    wings = (abs(u) / 0.98 + abs(v - 0.2) / 0.34 - 1) * 0.3     # cheekbones, pointed
    jaw = rbox(u, v, 0, 0.64, 0.6, 0.31, 0.06)
    d = min(smin(dome, wings, 0.14), jaw)
    if d > 0:
        return False, False
    au = abs(u)
    brow = -0.02 - 0.3 * (au - 0.12)
    eyes = ellipse(au, v, 0.42, 0.0, 0.31, 0.24) <= 0 and v >= brow
    nose_h = 0.26 <= v <= 0.48 and au <= 0.15 * (v - 0.26) / 0.22 + 0.01
    teeth = gaps(u, v, (-0.21, 0, 0.21), 0.64, 1.0, 0.05)
    return True, eyes or nose_h or teeth


SHAPES_R = {"r": r_shape}

VIOLET_DARK = (0.26, 0.24, 0.44)     # the marker's edge, outside (P67)
VIOLET_LIGHT = (0.6, 0.57, 0.84)     # and inside
BONE_LIGHT = (0.92, 0.91, 0.87)      # the marker's bone (P67)
BONE_SHADOW = (0.66, 0.6, 0.47)      # its cream shadow, deepened for 24 px


def planes(body_fn, s, zoom=1):
    """Painted planes: light from the top left on a soft height field, darker near every
    edge and hole, a little darker toward the jaw. An 'L' image of s x s. Radii are in true
    screen pixels times zoom, so a close-up keeps the look of the true-size pin."""
    k = 4 if zoom == 1 else 1
    big = down(mask(body_fn, s * k, ss=2), s * k)
    h = big.filter(ImageFilter.GaussianBlur(1.1 * k * zoom))
    o = round(0.9 * k * zoom)
    lit = ImageChops.subtract(h, ImageChops.offset(h, o, o), 1.0, 128)
    lit = lit.point(lambda a: round(255 * min(1, max(0, 0.78 + (a - 128) / 255 * 2.2))))
    occ = big.filter(ImageFilter.GaussianBlur(1.4 * k * zoom)).point(lambda a: round(255 * (0.5 + 0.5 * a / 255)))
    out = ImageChops.multiply(lit, occ)
    out = ImageChops.multiply(out, vgrad(out.size[0], 1.0, 0.82))
    return down(out, s)


def tone(shade, dark, light):
    """Two-tone paint: shade 0 is dark, 255 is light."""
    chans = [shade.point(lambda a, d=d, l=l: round(255 * (d + (l - d) * a / 255))) for d, l in zip(dark, light)]
    return Image.merge("RGB", chans)


def raid_style(mode):
    parts = r_shape
    body_fn, solid_fn = body_of(parts), solid_of(parts)

    def draw(fit, big):
        s = (17 if big else 15) * UI
        box = round(s + 20)
        p = Pin(box)
        body = cached(("r-body", s), lambda: down(mask(body_fn, s), s))
        solid = cached(("r-solid", s), lambda: down(mask(solid_fn, s), s))

        def grow(px):
            return cached(("r-grow", s, px), lambda: down(
                mask(solid_fn, s).filter(ImageFilter.MaxFilter(2 * round(px * SS) + 1)), s))
        shade = cached(("r-planes", s), lambda: planes(body_fn, s))
        p.layer(shadow(grow(1.6), box, 2.0, 0.65), (0, 0, 0), dy=1.5)
        if mode == "tinted":
            p.layer(grow(1.0), VIOLET_DARK)
            p.layer(grow(0.4), VIOLET_LIGHT)
            p.layer(solid, (0.05, 0.04, 0.03))
            p.layer(body, CLIENT[fit], shade=shade)
        elif mode == "edge":
            p.layer(grow(1.6), INK)
            p.layer(grow(1.0), CLIENT[fit], shade=bevel(64, 1.0, 0.6))
            p.layer(solid, (0.05, 0.04, 0.03))
            p.layer(body, BONE_LIGHT, shade=None)   # base, then the painted tones on top
            p.im.alpha_composite(paint(body, tone(shade, BONE_SHADOW, BONE_LIGHT), box))
        else:  # "eyes": bone and violet, the sockets and nose lit in the fit color
            p.layer(grow(1.0), VIOLET_DARK)
            p.layer(grow(0.4), VIOLET_LIGHT)
            glow = cached(("r-glow", s), lambda: ImageChops.subtract(solid, body).filter(ImageFilter.GaussianBlur(0.5)))
            p.layer(solid, (0.05, 0.04, 0.03))
            p.layer(glow, CLIENT[fit], shade=radial(64, 1.0, 0.5))
            p.im.alpha_composite(paint(body, tone(shade, BONE_SHADOW, BONE_LIGHT), box))
        return p.im
    return draw


def paint(alpha, rgb, box):
    """An RGBA tile of the box with a pre-colored image centered."""
    tile = Image.new("RGBA", (box, box), (0, 0, 0, 0))
    im = rgb.copy()
    im.putalpha(alpha)
    tile.paste(im, ((box - alpha.size[0]) // 2, (box - alpha.size[1]) // 2))
    return tile


# Round 9 (2026-12-07): the user prefers the bone-white skull (R2, R3: it keeps the "skull"
# idea and feels familiar) but its color must say more. Four ways to put the fit color around
# a white skull, and a trapezoid jaw: the sides slant straight from the cheek points to the
# jaw's bottom corners, with the base expanded (A) or the cheek points brought in (B).

def trap_shape(wing, base):
    def parts(x, y):
        u, v = (x - 0.5) * 2, (y - 0.5) * 2
        dome = ellipse(u, v, 0, -0.2, 0.95, 0.76)
        cheek_v, bottom = 0.2, 0.96
        if v <= cheek_v:
            lower = (abs(u) / wing + (cheek_v - v) / 0.34 - 1) * 0.3
        else:
            half = wing + (base - wing) * (v - cheek_v) / (bottom - cheek_v)
            lower = max(abs(u) - half, v - bottom)
        d = smin(dome, lower, 0.1)
        if d > 0:
            return False, False
        au = abs(u)
        brow = -0.02 - 0.3 * (au - 0.12)
        eyes = ellipse(au, v, 0.42, 0.0, 0.31, 0.24) <= 0 and v >= brow
        nose_h = 0.26 <= v <= 0.48 and au <= 0.15 * (v - 0.26) / 0.22 + 0.01
        teeth = gaps(u, v, (-0.23, 0, 0.23), 0.64, 1.0, 0.05)
        return True, eyes or nose_h or teeth
    return parts


# Round 10 (2026-12-08): round 9's jaws were a misunderstanding. Back to round 8's R skull
# (cheek points, step in to the jaw), with the jaw flared: wider at the bottom than at the top,
# as the user marked on the P67 screenshot (p67-mouth-detail, about 1.25 times).

def r_flare(top_half, bottom_half):
    def parts(x, y):
        u, v = (x - 0.5) * 2, (y - 0.5) * 2
        dome = ellipse(u, v, 0, -0.2, 0.95, 0.76)
        wings = (abs(u) / 0.98 + abs(v - 0.2) / 0.34 - 1) * 0.3
        top, bottom = 0.33, 0.96
        half = top_half + (bottom_half - top_half) * (v - top) / (bottom - top)
        jaw = max(abs(u) - half, top - v, v - bottom)
        d = min(smin(dome, wings, 0.14), jaw)
        if d > 0:
            return False, False
        au = abs(u)
        brow = -0.02 - 0.3 * (au - 0.12)
        eyes = ellipse(au, v, 0.42, 0.0, 0.31, 0.24) <= 0 and v >= brow
        nose_h = 0.26 <= v <= 0.48 and au <= 0.15 * (v - 0.26) / 0.22 + 0.01
        teeth = gaps(u, v, (-0.22, 0, 0.22), 0.64, 1.0, 0.05)
        return True, eyes or nose_h or teeth
    return parts


def placed(shape, left, top, w, h, tex):
    """A shape of w x h pixels at (left, top) inside a tex x tex box, as a unit shape."""
    return lambda x, y: (0 <= x * tex - left <= w and 0 <= y * tex - top <= h
                         and shape((x * tex - left) / w, (y * tex - top) / h))


def mix(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def white_style(mode, shape):
    parts = SHAPES[shape]
    body_fn, solid_fn = body_of(parts), solid_of(parts)

    def draw(fit, big):
        s = (17 if big else 15) * UI
        pad = 6                                 # room for edges and glows outside the skull
        n = s + 2 * pad
        box = round(n + 16)
        p = Pin(box)

        def m(fn, key):
            return cached(("w", key, shape, s), lambda: mask(placed(fn, pad, pad, s, s, n), n))
        body_big, solid_big = m(body_fn, "body"), m(solid_fn, "solid")
        body, solid = down(body_big, n), down(solid_big, n)

        def grow(px):
            return cached(("w-grow", shape, s, px), lambda: down(
                solid_big.filter(ImageFilter.MaxFilter(2 * round(px * SS) + 1)), n))
        shade = cached(("w-planes", shape, s), lambda: planes(placed(body_fn, pad, pad, s, s, n), n))
        light, dark = BONE_LIGHT, BONE_SHADOW
        if mode.startswith("line-"):
            # Round 11: stained bone with a 1 px outline that is dark but not black.
            line = {"line-ink": INK, "line-ink60": INK, "line-violet": VIOLET_DARK,
                    "line-fit": mix((0, 0, 0), CLIENT[fit], 0.35)}[mode]
            p.layer(shadow(grow(1.0), box, 2.0, 0.6), (0, 0, 0), dy=1.5)
            p.layer(grow(1.0), line)
        elif mode == "aura":
            glow = shadow(grow(1.8), box, 1.8, 1.0).point(lambda v: min(255, round(v * 2.2)))
            p.layer(glow, CLIENT[fit])
            p.layer(grow(0.8), INK)
        else:
            edge = {"edge": 2.4, "edge-eyes": 1.8, "stained": 1.6}[mode]
            p.layer(shadow(grow(edge + 0.8), box, 2.0, 0.6), (0, 0, 0), dy=1.5)
            p.layer(grow(edge + 0.8), INK)
            p.layer(grow(edge), CLIENT[fit], shade=bevel(64, 1.0, 0.62))
        p.layer(solid, (0.05, 0.04, 0.03))
        if mode == "edge-eyes":
            holes = ImageChops.subtract(solid, body).filter(ImageFilter.GaussianBlur(0.4))
            p.layer(holes, CLIENT[fit], shade=radial(64, 1.0, 0.55))
        if mode == "stained" or mode.startswith("line-"):
            k = 0.6 if mode == "line-ink60" else 0.4
            light, dark = mix(BONE_LIGHT, CLIENT[fit], k), mix(BONE_SHADOW, CLIENT[fit], k)
        p.im.alpha_composite(paint(body, tone(shade, dark, light), box))
        return p.im
    return draw


# Round 12 (2026-12-08): G4 picked (bone stained 60%, 1 px warm ink outline, subtle flare).
# The user asks for the raid marker's depth: a shadow under the brow ridge and around the
# orbits, shadowed planes under the cheekbones and beside the nose, light on the cheekbone
# ridges and the brow. Painted as bands in unit coordinates over the soft planes.

BONE_DEEP = (0.5, 0.42, 0.29)        # the marker's tan, for the deepest bands


def smooth(a, b, x):
    t = min(1, max(0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def depth_bands(u, v):
    """(dark, bright) from 0 to 1 at a point of the r_flare skull."""
    au = abs(u)
    e = ellipse(au, v, 0.42, 0.0, 0.31, 0.24)              # eye socket, negative inside
    brow = -0.02 - 0.3 * (au - 0.12)
    dark = 0.0
    if e <= 0 and v < brow:                                 # the brow overhang over the socket
        dark = 1.0
    elif 0 < e < 0.16:                                      # orbit rim, heavier above
        dark = (1 - e / 0.16) * (1.0 if v < 0.02 else 0.6)
    # Under the cheekbones: the plane that turns down and in toward the jaw.
    if au > 0.42:
        dark = max(dark, smooth(0.2, 0.34, v) * (1 - smooth(0.5, 0.62, v)) * smooth(0.42, 0.62, au))
    # Beside the nose.
    if 0.22 <= v <= 0.52:
        side = au - (0.15 * (v - 0.26) / 0.22 + 0.01)
        if 0 < side < 0.12:
            dark = max(dark, 0.7 * (1 - side / 0.12))
    bright = 0.0
    if 0.06 <= v <= 0.22 and au > 0.55:                     # cheekbone ridges
        bright = smooth(0.06, 0.12, v) * (1 - smooth(0.16, 0.22, v)) * smooth(0.55, 0.7, au)
    if 0.16 <= e <= 0.3 and v < -0.1:                       # the brow ridge, lit above the shadow
        bright = max(bright, 0.7 * (1 - abs(e - 0.23) / 0.07))
    spot = math.hypot((u + 0.3) / 0.5, (v + 0.62) / 0.3)     # top left of the dome
    if spot < 1:
        bright = max(bright, 0.6 * (1 - spot))
    return dark, bright


def depth_style(strength, zoom=1, box=None):
    """box: the tile's side in px (default: the skull plus room for the shadow); the
    texture export (scripts/make_marker_art.py) asks for 64, centered as in game."""
    parts = SHAPES["rf1"]
    body_fn, solid_fn = body_of(parts), solid_of(parts)
    ss = SS if zoom == 1 else 2

    def draw(fit, big):
        s = (17 if big else 15) * UI * zoom
        pad = 6 * zoom
        if box:     # an even canvas, so the skull's center lands on the texture's center
            pad = (2 * math.ceil((s + 2 * pad) / 2) - s) / 2
        n = s + 2 * pad
        p = Pin(box or round(n + 16 * zoom))
        key = ("h", s, ss)
        body_big = cached(key + ("body",), lambda: mask(placed(body_fn, pad, pad, s, s, n), n, ss=ss))
        solid_big = cached(key + ("solid",), lambda: mask(placed(solid_fn, pad, pad, s, s, n), n, ss=ss))
        body, solid = down(body_big, n), down(solid_big, n)
        line = cached(key + ("line",), lambda: down(
            solid_big.filter(ImageFilter.MaxFilter(2 * round(zoom * ss) + 1)), n))
        base = cached(key + ("planes",), lambda: planes(placed(body_fn, pad, pad, s, s, n), n, zoom))

        def bands():
            w = round(n)
            dk, br = Image.new("L", (w, w)), Image.new("L", (w, w))
            pd, pb = dk.load(), br.load()
            for j in range(w):
                for i in range(w):
                    u, v = ((i + 0.5 - pad) / s - 0.5) * 2, ((j + 0.5 - pad) / s - 0.5) * 2
                    if -1.1 < u < 1.1 and -1.1 < v < 1.1:
                        a, b = depth_bands(u, v)
                        pd[i, j], pb[i, j] = round(255 * a), round(255 * b)
            r = 0.035 * s                                   # soft, painted edges
            return dk.filter(ImageFilter.GaussianBlur(r)), br.filter(ImageFilter.GaussianBlur(r))
        dk, br = cached(key + ("bands",), bands)
        dk = dk.resize(base.size)
        br = br.resize(base.size)
        # shade = base * (1 - strength * dark) + 0.5 * strength * bright, per pixel
        bp, dp, hp = base.load(), dk.load(), br.load()
        out = Image.new("L", base.size)
        op = out.load()
        for j in range(base.size[1]):
            for i in range(base.size[0]):
                val = bp[i, j] * (1 - strength * dp[i, j] / 255) + 255 * 0.5 * strength * hp[i, j] / 255
                op[i, j] = max(0, min(255, round(val)))
        k = 0.6
        light = mix(BONE_LIGHT, CLIENT[fit], k)
        # G4's ramp (strength 0) keeps light and dark close; the depth needs the marker's
        # wider value range: the dark end goes down to 45% of the light, warmed toward tan.
        deep = mix(tuple(c * 0.45 for c in light), BONE_DEEP, 0.3)
        dark = mix(mix(BONE_SHADOW, CLIENT[fit], k), deep, strength)
        p.layer(shadow(line, p.box, 2.0 * zoom, 0.6), (0, 0, 0), dy=1.5 * zoom)
        p.layer(line, INK)
        p.layer(solid, (0.05, 0.04, 0.03))
        p.im.alpha_composite(paint(body, tone(out, dark, light), p.box))
        return p.im
    return draw


def closeups(out, styles, zoom=6):
    """Each style drawn large (zoom x true size) in the five fit colors, one row per style."""
    rows = []
    for name, strength in styles:
        draw = depth_style(strength, zoom) if strength is not None else None
        tiles = [draw(fit, False) for fit in FIT_ORDER] if draw else []
        rows.append(tiles)
    cell = max(t.size[0] for r in rows for t in r)
    sheet = Image.new("RGB", (cell * len(FIT_ORDER), cell * len(rows)), (204, 168, 102))
    for r, tiles in enumerate(rows):
        for c, t in enumerate(tiles):
            sheet.paste(t, (c * cell + (cell - t.size[0]) // 2, r * cell + (cell - t.size[1]) // 2), t)
    sheet.save(out)


def solid_of(parts):
    return lambda x, y: parts(x, y)[0]


def body_of(parts):
    def f(x, y):
        s, h = parts(x, y)
        return s and not h
    return f


SHAPES = {"today": skull_parts, "s1": s1_soft, "s2": s2_classic, "s3": s3_grim,
          "r": r_shape,
          "rf": r_flare(0.52, 0.66),
          "rf1": r_flare(0.53, 0.64),
          "rf2": r_flare(0.5, 0.74),
          "ra": trap_shape(0.98, 0.72),
          "rb": trap_shape(0.84, 0.62),
          "u1": u_shape(0.9, 0.76, -0.2, 0.68, 0.5, 0.25),
          "u2": u_shape(0.98, 0.8, -0.16, 0.68, 0.5, 0.25),
          "u3": u_shape(0.98, 0.8, -0.16, 0.72, 0.58, 0.29),
          "t1": t_shape(False, False), "t2": t_shape(True, False), "t3": t_shape(False, True)}


def skull_only(style, shape="today"):
    parts = SHAPES[shape]
    body_fn, solid_fn = body_of(parts), solid_of(parts)

    def draw(fit, big):
        s = (17 if big else 15) * UI            # 31 / 27 px box, skull art about 24 px wide small
        box = round(s + 20)
        p = Pin(box)
        body = cached(("e-body", shape, s), lambda: down(mask(body_fn, s), s))
        if style == "halo":
            solid = cached(("e-solid", shape, s), lambda: down(mask(solid_fn, s), s))
            halo = shadow(solid, box, 2.2, 1.0).point(lambda v: min(255, round(v * 1.8)))
            p.layer(halo, INK, opacity=0.85)
            # Eyes and teeth stay dark: a solid dark skull under the body.
            p.layer(solid, INK)
        else:
            def out():
                m = mask(solid_fn, s).filter(ImageFilter.MaxFilter(2 * SS + 1))  # 1 px
                return down(m, s)
            o = cached(("e-out", shape, s), out)
            p.layer(shadow(o, box, 2.0, 0.7), (0, 0, 0), dy=1.5)
            p.layer(o, INK)
        if style == "painted":
            def shade():
                # Volume: a vertical falloff, darker near every edge and hole (soft occlusion).
                occ = body.filter(ImageFilter.GaussianBlur(1.6))
                v = vgrad(body.size[0], 1.0, 0.62)
                return ImageChops.multiply(v, occ.point(lambda a: round(255 * (0.45 + 0.55 * a / 255))))
            p.layer(body, CLIENT[fit], shade=cached(("e-shade", shape, s), shade))
            spot = cached(("e-spot", s), lambda: down(mask(
                lambda x, y: (x - .4) ** 2 / .03 + (y - .3) ** 2 / .012 <= 1, s), s)
                .filter(ImageFilter.GaussianBlur(1.2)))
            p.layer(ImageChops.multiply(spot, body), (1, 1, 1), opacity=0.55)
        else:
            p.layer(body, CLIENT[fit], shade=vgrad(64, 1.0, 0.68))
        return p.im
    return draw


def shape_sheet(out, names):
    """Each shape large and flat, 192 px."""
    big = 192
    sheet = Image.new("RGB", (len(names) * (big + 24), big + 24), (239, 229, 207))
    for i, n in enumerate(names):
        m = down(mask(body_of(SHAPES[n]), big, ss=3), big)
        o = down(mask(solid_of(SHAPES[n]), big, ss=3).filter(ImageFilter.MaxFilter(9)), big)
        tile = Image.new("RGBA", (big, big), (0, 0, 0, 0))
        dark = Image.new("RGBA", (big, big), (40, 28, 15, 255)); dark.putalpha(o)
        light = Image.new("RGBA", (big, big), (225, 215, 190, 255)); light.putalpha(m)
        tile.alpha_composite(dark); tile.alpha_composite(light)
        sheet.paste(tile, (12 + i * (big + 24), 12), tile)
    sheet.save(out)


ROUNDS = {
    "1": {"a-coin": coin, "b-ink": ink, "c-plate": plate},
    "12": {"g4-ink-60": white_style("line-ink60", "rf1"),
           "h1-depth": depth_style(0.5),
           "h2-depth": depth_style(0.8)},
    "11": {"f4-stained": white_style("stained", "rf"),
           "g1-ink": white_style("line-ink", "rf1"),
           "g2-violet": white_style("line-violet", "rf1"),
           "g3-fit": white_style("line-fit", "rf1"),
           "g4-ink-60": white_style("line-ink60", "rf1")},
    "10": {"r2-edge": raid_style("edge"),
           "f1-edge": white_style("edge", "rf"),
           "f2-aura": white_style("aura", "rf"),
           "f4-stained": white_style("stained", "rf")},
    "9": {"w1-edge-a": white_style("edge", "ra"),
          "w1-edge-b": white_style("edge", "rb"),
          "w2-aura": white_style("aura", "ra"),
          "w3-edge-eyes": white_style("edge-eyes", "ra"),
          "w4-stained": white_style("stained", "ra")},
    "8": {"u3-dome-jaw": skull_only("painted", "u3"),
          "r1-tinted": raid_style("tinted"),
          "r2-edge": raid_style("edge"),
          "r3-eyes": raid_style("eyes")},
    "7": {"e3-painted": skull_only("painted"),
          "t1-jaw": skull_only("painted", "t1"),
          "u1-gaps": skull_only("painted", "u1"),
          "u2-dome": skull_only("painted", "u2"),
          "u3-dome-jaw": skull_only("painted", "u3")},
    "6": {"e3-painted": skull_only("painted"),
          "s2-classic": skull_only("painted", "s2"),
          "t1-jaw": skull_only("painted", "t1"),
          "t2-jaw-nose": skull_only("painted", "t2"),
          "t3-jaw-wide": skull_only("painted", "t3")},
    "5": {"e3-painted": skull_only("painted"),
          "s1-soft": skull_only("painted", "s1"),
          "s2-classic": skull_only("painted", "s2"),
          "s3-grim": skull_only("painted", "s3")},
    "4": {"d1-blue": plate3("disc", False),
          "e1-outline": skull_only("outline"),
          "e2-halo": skull_only("halo"),
          "e3-painted": skull_only("painted")},
    "3": {"c1-thin": plate2("fit", PLATE, 1.0),
          "d1-blue": plate3("disc", False),
          "d2-blue-square": plate3("square", False),
          "d3-inverse": plate3("disc", True),
          "d4-inverse-square": plate3("square", True)},
    "2": {"c1-thin": plate2("fit", PLATE, 1.0),
          "c2-bone": plate2(BONE, PLATE, 1.0),
          "c3-bone-glass": plate2(BONE, PLATE, 0.75),
          "c4-tooltip": plate2(BONE, TT_NAVY, 0.75, vignette=True)},
}


def composite(base, pins, draw, big):
    out = base.convert("RGBA")
    for pin in pins:
        im = draw(pin["fit"], big)
        w, h = im.size
        out.alpha_composite(im, (round(pin["x"] - w / 2), round(pin["y"] - h / 2)))
    return out.convert("RGB")


# Crops in screenshot pixels (3840x2160).
CROPS = {
    "small": ("p65-08-small", (470, 490, 800, 800), False),
    "maxi-north": ("p65-08-maxi", (1600, 500, 2240, 930), True),
    "maxi-south": ("p65-08-maxi", (1600, 1130, 2240, 1890), True),
}
FIND = {"p65-08-small": (60, 340, 1270, 1150), "p65-08-maxi": (400, 140, 3440, 2140)}
# Background patches for the five-color strips, from the clean small map: name, center.
PATCHES = [("sea", (440, 980)), ("coast", (490, 662)), ("yellow zone", (680, 635)),
           ("green zone", (650, 1020)), ("orange zone", (720, 980))]


def strips(src, draw, out):
    """Every fit color on every background patch, at both sizes: rows = patches."""
    cell = 64
    for big in (False, True):
        sheet = Image.new("RGB", (cell * len(FIT_ORDER), cell * len(PATCHES)))
        for r, (_, (cx, cy)) in enumerate(PATCHES):
            bg = src.crop((cx - cell // 2, cy - cell // 2, cx + cell // 2, cy + cell // 2)).convert("RGBA")
            for c, fit in enumerate(FIT_ORDER):
                tile = bg.copy()
                if draw:
                    im = draw(fit, big)
                    w, h = im.size
                    tile.alpha_composite(im, ((cell - w) // 2, (cell - h) // 2))
                sheet.paste(tile.convert("RGB"), (c * cell, r * cell))
        sheet.save(f"{out}-{'large' if big else 'small'}.png")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
    if len(args) != 2 or opts.get("round", "12") not in ROUNDS:
        sys.exit(__doc__)
    shots, outdir = args
    directions = ROUNDS[opts.get("round", "12")]
    os.makedirs(outdir, exist_ok=True)
    pins = {}
    for name, crop in FIND.items():
        res = subprocess.run([sys.executable, os.path.join(HERE, "find_pins.py"),
                              f"{shots}/{name}.png", f"{shots}/{name}-clean.png",
                              ",".join(map(str, crop))], capture_output=True, text=True, check=True)
        pins[name] = json.loads(res.stdout)
    json.dump(pins, open(f"{outdir}/pins.json", "w"), indent=1)
    clean = {n: Image.open(f"{shots}/{n}-clean.png").convert("RGB") for n in FIND}
    for key, (name, box, big) in CROPS.items():
        Image.open(f"{shots}/{name}.png").convert("RGB").crop(box).save(f"{outdir}/today-{key}.png")
        for d, draw in directions.items():
            composite(clean[name], pins[name], draw, big).crop(box).save(f"{outdir}/{d}-{key}.png")
    for d, draw in {"today": today, **directions}.items():
        strips(clean["p65-08-small"], draw, f"{outdir}/{d}-strip")
    shape_sheet(f"{outdir}/shapes.png", opts.get("shapes", "r,rf1,rf").split(","))
    if opts.get("round", "12") == "12":
        closeups(f"{outdir}/closeups.png", [("g4", 0.0), ("h1", 0.5), ("h2", 0.8)])
    print("wrote", outdir)


if __name__ == "__main__":
    main()
