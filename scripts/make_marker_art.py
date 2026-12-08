"""Export the threat pin textures (notes/spec-art-threat-pin.md, "The approved pin").

The pin is the round 12 H2 skull (depth_style(0.8) in scripts/art_directions.py): bone
stained 60% toward the fit color, painted depth, a 1 px warm ink outline and a soft shadow.
Its color is bone plus a share of the fit color, which one texture tinted by SetVertexColor
cannot draw (the tint multiplies). Every pixel of the drawing is affine in the fit color F:

    premultiplied color = A + F * B,   alpha = coverage

with B one scalar per pixel. Two layers with plain alpha blending give exactly that:

  threat-bone-<size>.tga   pre-colored, never tinted: outline, shadow, holes, the bone's
                           untinted part (alpha a1, color C1)
  threat-tint-<size>.tga   white, alpha a2 = B; tinted in game with the fit color
                           from GetQuestDifficultyColor (Pins.lua)

Tint over bone gives a2 * F + (1 - a2) * a1 * C1, so a1 = (coverage - B) / (1 - B) and
C1 = A / (coverage - B).

<size> is small (skull 15 UI units, small map) or large (17, maximized map). Each file is
64x64, drawn one texture pixel per screen pixel at the user's setup at minimum zoom
(1.8 px per UI unit, P65), so Pins.xml draws it at 64 / 1.8 UI units, centered on the pin.
New files need a client restart; changed ones reload on /reload.

The self-check recombines both layers as the game does, from the 8-bit files, in the five
client colors and compares with the approved drawing (max error in 0-255 steps).
With --preview=<file.png>, it also writes the recombined pins on a parchment strip.

Needs Pillow (local tooling only). Usage: python scripts/make_marker_art.py <outdir> [--preview=<file.png>]
"""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art_directions as art  # noqa: E402

TEX = 64
STRENGTH = 0.8          # H2
UI = art.UI
SIZES = {"small": False, "large": True}
PARCHMENT = (204, 168, 102)


def render(draw, color, big):
    """The approved drawing for any fit color: RGBA floats (0-1), straight alpha."""
    art.CLIENT["_probe"] = color
    im = draw("_probe", big)
    del art.CLIENT["_probe"]
    return [[tuple(c / 255 for c in px) for px in row] for row in rows(im)]


def rows(im):
    w, h = im.size
    raw = im.tobytes()                           # RGBA, 4 bytes a pixel
    data = [tuple(raw[i:i + 4]) for i in range(0, len(raw), 4)]
    return [data[j * w:(j + 1) * w] for j in range(h)]


def split(draw, big):
    """The two layers as rows of (r, g, b, a) floats, from renders with F = 0 and F = 1."""
    zero, one = render(draw, (0, 0, 0), big), render(draw, (1, 1, 1), big)
    bone, tint = [], []
    for z_row, o_row in zip(zero, one):
        b_row, t_row = [], []
        for z, o in zip(z_row, o_row):
            cov = z[3]
            a_prem = [c * cov for c in z[:3]]
            # B per channel; the drawing makes it one scalar, the mean absorbs rounding.
            b = sum(o[k] * o[3] - a_prem[k] for k in range(3)) / 3
            b = min(max(b, 0.0), cov)
            a2 = b
            rest = cov - a2
            a1 = rest / (1 - a2) if a2 < 1 else 0.0
            c1 = [min(max(c / rest, 0.0), 1.0) for c in a_prem] if rest > 1e-6 else [0, 0, 0]
            b_row.append((*c1, a1))
            t_row.append((1.0, 1.0, 1.0, a2))
        bone.append(b_row)
        tint.append(t_row)
    return bone, tint


def quantize(layer):
    return [[tuple(round(min(max(c, 0), 1) * 255) for c in px) for px in row] for row in layer]


def write_tga(path, layer):
    """32-bit uncompressed, top-left origin (descriptor 0x28), as Media/probe-white.tga."""
    h, w = len(layer), len(layer[0])
    data = bytearray([0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                      w & 255, w >> 8, h & 255, h >> 8, 32, 0x28])
    for row in layer:
        for r, g, b, a in row:
            data += bytes([b, g, r, a])          # TGA stores BGRA
    open(path, "wb").write(data)


def recombine(bone, tint, color):
    """Tint over bone with plain alpha blending, 8-bit layers in: RGBA floats, straight alpha."""
    out = []
    for b_row, t_row in zip(bone, tint):
        row = []
        for (r1, g1, b1, a1), (_, _, _, a2) in zip(b_row, t_row):
            a1, a2 = a1 / 255, a2 / 255
            under = [c / 255 * a1 * (1 - a2) for c in (r1, g1, b1)]
            prem = [u + a2 * f for u, f in zip(under, color)]
            a = a2 + a1 * (1 - a2)
            row.append(tuple([c / a for c in prem] if a > 0 else [0, 0, 0]) + (a,))
        out.append(row)
    return out


def max_error(got, want):
    """Largest difference after compositing both on parchment, in 0-255 steps."""
    worst = 0.0
    for g_row, w_row in zip(got, want):
        for g, w in zip(g_row, w_row):
            for k in range(3):
                bg = PARCHMENT[k] / 255
                cg = g[k] * g[3] + bg * (1 - g[3])
                cw = w[k] * w[3] + bg * (1 - w[3])
                worst = max(worst, abs(cg - cw) * 255)
    return worst


def to_image(layer):
    im = Image.new("RGBA", (len(layer[0]), len(layer)))
    im.putdata([tuple(round(min(max(c, 0), 1) * 255) for c in px) for row in layer for px in row])
    return im


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
    if len(args) != 1:
        sys.exit(__doc__)
    outdir = args[0]
    draw = art.depth_style(STRENGTH, box=TEX)
    strip = []
    worst = 0.0
    for size, big in SIZES.items():
        bone, tint = (quantize(layer) for layer in split(draw, big))
        write_tga(f"{outdir}/threat-bone-{size}.tga", bone)
        write_tga(f"{outdir}/threat-tint-{size}.tga", tint)
        for fit in art.FIT_ORDER:
            color = art.CLIENT[fit]
            got, want = recombine(bone, tint, color), render(draw, color, big)
            err = max_error(got, want)
            worst = max(worst, err)
            print(f"{size:5} {fit:6} max error {err:.2f}")
            strip.append(to_image(got))
    print(f"wrote threat-bone/tint-small/large.tga to {outdir}; worst error {worst:.2f} of 255")
    if "preview" in opts:
        sheet = Image.new("RGB", (TEX * len(art.FIT_ORDER), TEX * len(SIZES)), PARCHMENT)
        for i, im in enumerate(strip):
            sheet.paste(im, ((i % 5) * TEX, (i // 5) * TEX), im)
        sheet.save(opts["preview"])
        print("wrote", opts["preview"])


if __name__ == "__main__":
    main()
