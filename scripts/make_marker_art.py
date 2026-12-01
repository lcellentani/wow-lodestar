"""Draw the threat pin textures (notes/spec-5.4-threat-markers.md, and the two-size pins in
notes/label-style-exploration-2026-11-08.md, "Current choice"). Since step 5.7
(notes/spec-5.7-skull-pins-tooltip.md) the pin is a skull on a disc with no range tab.

Every file is white with the shape in the alpha channel, tinted in game with SetVertexColor
(P46). New files need a client restart; changed ones reload on /reload.

Shared by both pin sizes (the shapes scale cleanly from 64 pixels down to 30 or 22):

  threat-disc.tga               64x64   filled disc: the edge (fit color) and the dark plate
  threat-skull.tga              64x64   flat skull: the fit-colored symbol

One per pin size (small map, maximized map), drawn one texture pixel per screen pixel:

  threat-shadow-disc-<size>.tga 64x64   the disc's soft shadow, drawn at 64x64 on the disc's
                                        center, moved SHADOW_DROP pixels down

The shadow carries its opacity (SHADOW_ALPHA) in the alpha channel: tint it black.

With --preview=<file.png>, it also renders both pins as the template would compose them
(shadow, edge, plate 1 edge smaller, skull) in three fit colors on parchment, at --scale
pixels per screen pixel.

Usage: python scripts/make_marker_art.py <outdir> [--preview=<file.png>] [--scale=6]
"""
import math
import struct
import sys
import zlib

SS = 4  # supersamples per axis for anti-aliased edges

# Pin layout in screen pixels, as in Pins.xml: "small" for the small map, "large" for the
# maximized map.
SIZES = {
    "small": dict(disc=22, edge=2, skull=14),
    "large": dict(disc=30, edge=3, skull=20),
}

SHADOW_BLUR = 5.0                            # Gaussian sigma in pixels (the mockup's "5 px")
SHADOW_PAD = math.ceil(2.6 * SHADOW_BLUR)    # 13: blur reach, the preview's margin
SHADOW_DROP = 0.3 * SHADOW_BLUR              # 1.5 pixels down, as in the mockup
SHADOW_ALPHA = 0.75
SHADOW_TEX = 64

PLATE = (0.1, 0.08, 0.05)
PARCHMENT = (0.80, 0.66, 0.40)
SHADOW = (0.0, 0.0, 0.0)
# Roughly what GetQuestDifficultyColor returns: red, yellow, green.
FITS = [(1.0, 0.1, 0.1), (1.0, 1.0, 0.0), (0.25, 0.75, 0.25)]


# Shapes in unit coordinates: x and y from 0 to 1, y pointing down. Each returns True inside.

def disc(x, y):
    return (x - 0.5) ** 2 + (y - 0.5) ** 2 <= 0.5 ** 2


def skull(x, y):
    # The skull chosen in the 2026-11-07 mockups: a dome with straight sides, cheekbones
    # angling in to a square jaw, large low eyes, three teeth, no nose. Drawn in the
    # mockup's units (x -8..8, y -9..7), scaled to fill the texture with a small margin.
    sx = (x * 64 - 32) / 3.6
    sy = (y * 64 - 32) / 3.6 - 1
    ax = abs(sx)
    if sy <= -1:
        inside = sx ** 2 + (sy + 1) ** 2 <= 8 ** 2      # dome
    elif sy <= 2:
        inside = ax <= 8                                 # straight sides
    elif sy <= 4:
        inside = ax <= 8 - (sy - 2) * 1.5                # cheekbones, 8 in to 5
    else:
        inside = sy <= 7 and ax <= 5                     # jaw
    if not inside:
        return False
    eyes = (ax - 3.2) ** 2 + (sy + 0.5) ** 2 <= 2.2 ** 2
    teeth = 4.5 <= sy and min(abs(sx + 2.5), ax, abs(sx - 2.5)) <= 0.55
    return not (eyes or teeth)


def coverage(shape, w, h):
    rows = []
    for j in range(h):
        line = []
        for i in range(w):
            n = 0
            for sj in range(SS):
                for si in range(SS):
                    if shape((i + (si + 0.5) / SS) / w, (j + (sj + 0.5) / SS) / h):
                        n += 1
            line.append(n / (SS * SS))
        rows.append(line)
    return rows


def blur(alpha, sigma):
    """Separable Gaussian blur; outside the image counts as empty."""
    reach = math.ceil(3 * sigma)
    kernel = [math.exp(-(k * k) / (2 * sigma * sigma)) for k in range(-reach, reach + 1)]
    total = sum(kernel)
    kernel = [k / total for k in kernel]
    h, w = len(alpha), len(alpha[0])

    def run(get, n, length):
        return [sum(kernel[k + reach] * get(n, i + k) for k in range(-reach, reach + 1)
                    if 0 <= i + k < length) for i in range(length)]

    rows = [run(lambda j, i: alpha[j][i], j, w) for j in range(h)]
    cols = [run(lambda i, j: rows[j][i], i, h) for i in range(w)]
    return [[cols[i][j] for i in range(w)] for j in range(h)]


def placed(shape, left, top, w, h, tex):
    """A shape of w x h pixels at (left, top) inside a tex x tex texture, as a unit shape."""
    return lambda x, y: (0 <= x * tex - left <= w and 0 <= y * tex - top <= h
                         and shape((x * tex - left) / w, (y * tex - top) / h))


def shadow_disc_art(size):
    d = SIZES[size]["disc"]
    off = (SHADOW_TEX - d) / 2
    sil = coverage(placed(disc, off, off, d, d, SHADOW_TEX), SHADOW_TEX, SHADOW_TEX)
    return [[a * SHADOW_ALPHA for a in line] for line in blur(sil, SHADOW_BLUR)]


def write_tga(path, alpha):
    h, w = len(alpha), len(alpha[0])
    # 32-bit uncompressed, top-left origin (descriptor 0x28), as Media/probe-white.tga.
    data = bytearray([0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                      w & 255, w >> 8, h & 255, h >> 8, 32, 0x28])
    for line in alpha:
        for a in line:
            data += bytes([255, 255, 255, round(min(max(a, 0), 1) * 255)])
    open(path, "wb").write(data)


def write_png(path, pixels):
    h, w = len(pixels), len(pixels[0])
    raw = bytearray()
    for line in pixels:
        raw.append(0)
        for r, g, b in line:
            raw += bytes([round(r * 255), round(g * 255), round(b * 255)])

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))

    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    open(path, "wb").write(png)


# Preview: blend shapes or textures onto a canvas at scale pixels per screen pixel.

def blend(canvas, j, i, color, a):
    if a > 0 and 0 <= j < len(canvas) and 0 <= i < len(canvas[0]):
        r, g, b = canvas[j][i]
        canvas[j][i] = (r + (color[0] - r) * a, g + (color[1] - g) * a, b + (color[2] - b) * a)


def paint(canvas, shape, left, top, w, h, color, scale):
    """Blend a shape, placed in screen pixels."""
    x0, y0 = round(left * scale), round(top * scale)
    pw, ph = round(w * scale), round(h * scale)
    for j, line in enumerate(coverage(shape, pw, ph)):
        for i, a in enumerate(line):
            blend(canvas, y0 + j, x0 + i, color, a)


def sample(alpha, u, v):
    """Bilinear alpha at texture pixel coordinates (pixel centers at +0.5)."""
    h, w = len(alpha), len(alpha[0])
    u, v = min(max(u - 0.5, 0), w - 1), min(max(v - 0.5, 0), h - 1)
    i, j = min(int(u), w - 2), min(int(v), h - 2)
    fu, fv = u - i, v - j
    top = alpha[j][i] * (1 - fu) + alpha[j][i + 1] * fu
    bottom = alpha[j + 1][i] * (1 - fu) + alpha[j + 1][i + 1] * fu
    return top * (1 - fv) + bottom * fv


def paint_texture(canvas, alpha, left, top, w, h, color, scale):
    """Blend a texture drawn w x h at (left, top)."""
    th, tw = len(alpha), len(alpha[0])
    x0, y0 = round(left * scale), round(top * scale)
    for j in range(round(h * scale)):
        v = (j + 0.5) / scale * th / h
        for i in range(round(w * scale)):
            u = (i + 0.5) / scale * tw / w
            blend(canvas, y0 + j, x0 + i, color, sample(alpha, u, v))


def draw_pin(canvas, size, cx, top, color, scale, shadow):
    s = SIZES[size]
    d, e, sk = s["disc"], s["edge"], s["skull"]
    left = cx - d / 2
    paint_texture(canvas, shadow, cx - SHADOW_TEX / 2, top + d / 2 - SHADOW_TEX / 2 + SHADOW_DROP,
                  SHADOW_TEX, SHADOW_TEX, SHADOW, scale)
    # Edge, then the plate one edge smaller, then the skull, as the template's layers.
    paint(canvas, disc, left, top, d, d, color, scale)
    paint(canvas, disc, left + e, top + e, d - 2 * e, d - 2 * e, PLATE, scale)
    paint(canvas, skull, cx - sk / 2, top + (d - sk) / 2, sk, sk, color, scale)


def preview(path, scale, shadows):
    row_h = {size: SIZES[size]["disc"] + 2 * SHADOW_PAD for size in SIZES}
    cell_w = max(s["disc"] for s in SIZES.values()) + 2 * SHADOW_PAD
    width, height = cell_w * len(FITS), sum(row_h.values())
    canvas = [[PARCHMENT] * round(width * scale) for _ in range(round(height * scale))]
    y = 0
    for size in SIZES:
        for k, color in enumerate(FITS):
            draw_pin(canvas, size, k * cell_w + cell_w / 2, y + SHADOW_PAD, color, scale, shadows[size])
        y += row_h[size]
    write_png(path, canvas)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
    if len(args) != 1:
        sys.exit(__doc__)
    outdir = args[0]
    write_tga(f"{outdir}/threat-disc.tga", coverage(disc, 64, 64))
    write_tga(f"{outdir}/threat-skull.tga", coverage(skull, 64, 64))
    shadows = {}
    for size in SIZES:
        shadows[size] = shadow_disc_art(size)
        write_tga(f"{outdir}/threat-shadow-disc-{size}.tga", shadows[size])
    print(f"shadow drop {SHADOW_DROP}, preview margin {SHADOW_PAD}")
    print("wrote threat-disc, threat-skull and threat-shadow-disc-small/large to", outdir)
    if "preview" in opts:
        preview(opts["preview"], float(opts.get("scale", 6)), shadows)
        print("preview", opts["preview"])


if __name__ == "__main__":
    main()
