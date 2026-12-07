"""Art pass 1 (notes/spec-art-threat-pin.md, step 2): draw three threat pin directions and
composite them at true on-screen size onto the P65 screenshots.

Every direction is built as the game would build it: layers of grey textures (shade in the
color channels, shape in alpha) multiplied by a vertex color, so each can ship as tinted
white or grey files (P46, Pins.lua). Sizes are screen pixels on the user's setup at minimum
zoom: 1 UI unit = 1.8 px (P65).

Needs Pillow (local tooling only). Writes PNGs into <outdir>.

Usage: python scripts/art_directions.py <screenshots/p65> <outdir>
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


DIRECTIONS = {"a-coin": coin, "b-ink": ink, "c-plate": plate}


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
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    shots, outdir = sys.argv[1], sys.argv[2]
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
        for d, draw in DIRECTIONS.items():
            composite(clean[name], pins[name], draw, big).crop(box).save(f"{outdir}/{d}-{key}.png")
    for d, draw in DIRECTIONS.items():
        strips(clean["p65-08-small"], draw, f"{outdir}/{d}-strip")
    print("wrote", outdir)


if __name__ == "__main__":
    main()
