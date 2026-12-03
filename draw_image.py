#!/usr/bin/env python3
"""Draw an original cute kitten picture for the make.fun kitten showdown.

The scene is rendered with PIL only (no external images and no network):
a tiny orange kitten with oversized eyes sits on a warm rug, one paw resting
on a teal ball of yarn while a loose strand curls toward its other paw.
The artwork is drawn at 2048x2048 and downscaled to a 1024x1024 PNG.
"""

from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

S = 2048
OUT = 1024
HERE = Path(__file__).resolve().parent


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def heart(draw, cx, cy, size, fill):
    r = size * 0.52
    draw.ellipse((cx - r, cy - r * 0.75, cx, cy + r * 0.25), fill=fill)
    draw.ellipse((cx, cy - r * 0.75, cx + r, cy + r * 0.25), fill=fill)
    draw.polygon(
        [(cx - r * 0.92, cy - r * 0.05), (cx + r * 0.92, cy - r * 0.05), (cx, cy + r * 1.05)],
        fill=fill,
    )


def bezier(points, steps=80):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = points
    out = []
    for i in range(steps + 1):
        t = i / steps
        u = 1 - t
        x = u**3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t**3 * x3
        y = u**3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t**3 * y3
        out.append((x, y))
    return out


def main():
    img = Image.new("RGB", (S, S), (255, 243, 223))
    d = ImageDraw.Draw(img, "RGBA")

    # Warm vertical background with a soft sun glow behind the kitten.
    top = (255, 248, 232)
    bottom = (255, 205, 178)
    for y in range(S):
        d.line((0, y, S, y), fill=lerp(top, bottom, y / S))
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((420, 170, 1628, 1378), fill=(255, 255, 255, 92))
    img = Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(90)))
    d = ImageDraw.Draw(img, "RGBA")

    # Subtle wall dots and floating hearts keep the background playful.
    for x, y, r in [(250, 300, 18), (1770, 330, 22), (330, 640, 14), (1710, 700, 16), (520, 210, 12), (1530, 190, 13)]:
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 105))
    heart(d, 330, 470, 78, (255, 122, 151, 150))
    heart(d, 1718, 520, 64, (255, 122, 151, 135))
    heart(d, 1560, 300, 46, (255, 160, 178, 125))

    # Rug and soft ground shadow.
    d.ellipse((170, 1390, 1878, 1965), fill=(255, 226, 199, 255), outline=(238, 176, 145, 255), width=10)
    d.ellipse((300, 1460, 1748, 1890), outline=(255, 190, 160, 180), width=8)
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse((430, 1580, 1620, 1855), fill=(126, 72, 48, 88))
    img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(38)))
    d = ImageDraw.Draw(img, "RGBA")

    fur = (255, 180, 94, 255)
    fur_light = (255, 227, 179, 255)
    cream = (255, 241, 214, 255)
    stripe = (224, 123, 57, 255)
    outline = (139, 76, 43, 255)
    pink = (255, 111, 145, 255)
    inner_ear = (255, 159, 178, 255)

    # Tail curling around the left side of the body, drawn as a thick outlined arc.
    tail_box = (285, 1245, 835, 1795)
    d.arc(tail_box, 78, 292, fill=outline, width=142)
    d.arc(tail_box, 78, 292, fill=fur, width=116)
    d.ellipse((545, 1215, 690, 1360), fill=fur, outline=outline, width=10)
    for x, y, dx, dy in [(392, 1450, 58, 26), (405, 1585, 62, 12), (475, 1705, 54, -18)]:
        d.line((x - dx, y - dy, x + dx, y + dy), fill=stripe, width=20)

    # Body, belly, and little feet.
    d.ellipse((610, 1080, 1438, 1760), fill=fur, outline=outline, width=12)
    d.ellipse((760, 1240, 1288, 1715), fill=cream)
    d.ellipse((585, 1605, 860, 1765), fill=fur_light, outline=outline, width=10)
    d.ellipse((1188, 1605, 1463, 1765), fill=fur_light, outline=outline, width=10)
    for x in (690, 755, 820, 1295, 1360, 1425):
        d.line((x, 1665, x, 1725), fill=stripe, width=10)

    # Ears behind the head.
    d.polygon([(635, 650), (560, 330), (905, 455)], fill=fur, outline=outline)
    d.polygon([(1413, 650), (1488, 330), (1143, 455)], fill=fur, outline=outline)
    d.polygon([(665, 585), (625, 410), (820, 490)], fill=inner_ear)
    d.polygon([(1383, 585), (1423, 410), (1228, 490)], fill=inner_ear)
    d.line((635, 650, 560, 330, 905, 455), fill=outline, width=12, joint="curve")
    d.line((1413, 650, 1488, 330, 1143, 455), fill=outline, width=12, joint="curve")

    # Big round head with cheek fluff.
    d.ellipse((545, 430, 1503, 1265), fill=fur, outline=outline, width=13)
    d.ellipse((520, 835, 760, 1125), fill=fur)
    d.ellipse((1288, 835, 1528, 1125), fill=fur)
    d.ellipse((700, 885, 1348, 1235), fill=cream)

    # Forehead tabby stripes.
    for x, y1, y2 in [(900, 505, 610), (1024, 480, 600), (1148, 505, 610)]:
        d.line((x, y1, x, y2), fill=stripe, width=24)
    d.arc((790, 545, 1258, 760), 205, 335, fill=stripe, width=16)

    # Oversized glossy eyes.
    for cx in (825, 1223):
        d.ellipse((cx - 105, 735, cx + 105, 985), fill=(255, 255, 255, 255), outline=outline, width=8)
        d.ellipse((cx - 78, 760, cx + 78, 965), fill=(92, 52, 28, 255))
        d.ellipse((cx - 48, 800, cx + 48, 930), fill=(43, 24, 16, 255))
        d.ellipse((cx - 42, 785, cx + 8, 845), fill=(255, 255, 255, 255))
        d.ellipse((cx + 22, 885, cx + 58, 922), fill=(255, 255, 255, 230))
        d.arc((cx - 120, 700, cx + 120, 820), 190, 350, fill=outline, width=13)

    # Blush, nose, mouth, and whiskers.
    d.ellipse((650, 950, 825, 1045), fill=(255, 151, 171, 145))
    d.ellipse((1223, 950, 1398, 1045), fill=(255, 151, 171, 145))
    d.polygon([(975, 960), (1073, 960), (1024, 1018)], fill=pink, outline=outline)
    d.line((1024, 1018, 1024, 1052), fill=outline, width=10)
    d.arc((930, 1005, 1024, 1095), 15, 165, fill=outline, width=11)
    d.arc((1024, 1005, 1118, 1095), 15, 165, fill=outline, width=11)
    for y, dy in [(965, -28), (1005, 0), (1045, 30)]:
        d.line((690, y, 430, y + dy), fill=(145, 92, 62, 210), width=9)
        d.line((1358, y, 1618, y + dy), fill=(145, 92, 62, 210), width=9)

    # Front paws: one reaching toward the yarn, one tucked on the belly.
    d.ellipse((650, 1325, 905, 1515), fill=fur_light, outline=outline, width=11)
    d.ellipse((1143, 1325, 1398, 1515), fill=fur_light, outline=outline, width=11)
    for x in (735, 795, 855, 1228, 1288, 1348):
        d.line((x, 1405, x, 1470), fill=stripe, width=10)

    # Teal yarn ball with wrapped strands.
    ball = (1320, 1470, 1845, 1995)
    d.ellipse(ball, fill=(87, 199, 184, 255), outline=(38, 122, 116, 255), width=12)
    for box, start, end in [
        ((1365, 1515, 1800, 1950), 15, 330),
        ((1345, 1585, 1825, 1905), 190, 520),
        ((1430, 1495, 1760, 1980), 80, 430),
        ((1335, 1660, 1830, 1810), 0, 360),
    ]:
        d.arc(box, start, end, fill=(38, 122, 116, 255), width=17)
    for x, y in [(1450, 1580), (1585, 1535), (1710, 1600), (1500, 1760), (1660, 1810)]:
        d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=(180, 242, 232, 190))

    # Loose yarn strand curling from the ball and tucking under the left paw.
    strand = bezier(((1405, 1525), (1195, 1415), (985, 1585), (815, 1468)))
    d.line(strand, fill=(38, 122, 116, 255), width=24, joint="curve")
    d.line(strand, fill=(120, 224, 210, 255), width=9, joint="curve")
    d.ellipse((650, 1325, 905, 1515), fill=fur_light, outline=outline, width=11)
    for x in (735, 795, 855):
        d.line((x, 1405, x, 1470), fill=stripe, width=10)

    # Tiny sparkles for a polished finish.
    for cx, cy, r in [(455, 790, 34), (1640, 835, 30), (610, 250, 24), (1450, 250, 22)]:
        d.line((cx - r, cy, cx + r, cy), fill=(255, 255, 255, 210), width=10)
        d.line((cx, cy - r, cx, cy + r), fill=(255, 255, 255, 210), width=10)
        d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(255, 214, 120, 255))

    final = img.convert("RGB").resize((OUT, OUT), Image.LANCZOS)
    final.save(HERE / "entry.png", format="PNG", optimize=True)
    print(f"wrote {HERE / 'entry.png'} ({OUT}x{OUT})")


if __name__ == "__main__":
    main()
