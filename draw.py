#!/usr/bin/env python3
"""Render THE FRIDAY LEDGER (make.fun news-image-20261127) with PIL.

Draws at 2x supersampling (2048x2048) and downscales with Lanczos to the
final 1024x1024 entry.png. All layout coordinates below are in final-size
pixels; the s() helper scales them to the drawing canvas.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

import stories

S = 2
W = 1024 * S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 242, 231)
INK = (26, 22, 17)
MUTE = (96, 88, 76)
RULE = (58, 50, 40)
RED = (163, 22, 33)
GOLD = (146, 106, 20)
BAND = (24, 21, 18)
CHIP_OK = (30, 92, 52)
CHIP_CLAIM = (163, 22, 33)
CHIP_FC = (30, 70, 140)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF = FD + "DejaVuSerif.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"

_cache = {}


def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, int(size * S))
    return _cache[key]


def s(v):
    return v * S


img = Image.new("RGB", (W, W), PAPER)
d = ImageDraw.Draw(img, "RGBA")


def text(x, y, txt, font, fill=INK, anchor="la"):
    d.text((s(x), s(y)), txt, font=font, fill=fill, anchor=anchor)


def text_c(cx, y, txt, font, fill=INK):
    d.text((s(cx), s(y)), txt, font=font, fill=fill, anchor="ma")


def tw(txt, font):
    return d.textlength(txt, font=font) / S


def wrap(txt, font, maxw):
    words, lines, cur = txt.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if tw(trial, font) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def rect(x, y, w_, h_, fill=None, outline=None, width=1):
    box = [s(x), s(y), s(x + w_), s(y + h_)]
    if fill:
        d.rectangle(box, fill=fill)
    if outline:
        d.rectangle(box, outline=outline, width=max(1, int(width * S)))


def line(x1, y1, x2, y2, fill=RULE, width=1):
    d.line([s(x1), s(y1), s(x2), s(y2)], fill=fill, width=max(1, int(width * S)))


def chip(x, y, label):
    fill = {"REPORTED": CHIP_OK, "CLAIM": CHIP_CLAIM, "FORECAST": CHIP_FC}[label]
    f = F(SANS_B, 8.5)
    w_ = tw(label, f) + 10
    rect(x, y, w_, 13, fill=fill)
    text(x + w_ / 2, y + 2.2, label, f, fill=(255, 255, 255), anchor="ma")
    return w_


# ---------------------------------------------------------------- scenes
def grad(x, y, w_, h_, top, bot):
    steps = 24
    for i in range(steps):
        t = i / steps
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        yy = y + h_ * i / steps
        rect(x, yy, w_, h_ / steps + 1, fill=c)


def sun(x, y, r, fill=(250, 205, 92)):
    d.ellipse([s(x - r), s(y - r), s(x + r), s(y + r)], fill=fill)


def flame(x, y, sc, col=(232, 110, 30)):
    pts = [(x, y - 16 * sc), (x + 6 * sc, y - 4 * sc), (x + 9 * sc, y + 4 * sc),
           (x + 4 * sc, y + 10 * sc), (x - 4 * sc, y + 10 * sc),
           (x - 9 * sc, y + 4 * sc), (x - 6 * sc, y - 4 * sc)]
    d.polygon([(s(px), s(py)) for px, py in pts], fill=col)
    pts2 = [(px, y + (py - y) * 0.55) for px, py in pts]
    d.polygon([(s(px), s(py)) for px, py in pts2], fill=(250, 196, 64))


def scene(kind, x, y, w_, h_):
    rect(x, y, w_, h_, fill=(230, 222, 203))
    if kind == "oil":
        grad(x, y, w_, h_ * 0.62, (64, 84, 112), (168, 142, 96))
        sun(x + w_ * 0.78, y + h_ * 0.24, 9)
        grad(x, y + h_ * 0.62, w_, h_ * 0.38, (38, 74, 96), (22, 46, 66))
        for i in range(5):
            yy = y + h_ * (0.68 + i * 0.06)
            line(x + 8 + (i % 2) * 14, yy, x + 40 + (i % 2) * 14, yy,
                 fill=(140, 180, 200), width=1)
        bx, by = x + w_ * 0.30, y + h_ * 0.615
        d.polygon([(s(bx), s(by)), (s(bx + 78), s(by)), (s(bx + 68), s(by + 10)),
                   (s(bx + 10), s(by + 10))], fill=(28, 27, 30))
        rect(bx + 4, by - 2, 70, 2.5, fill=(168, 44, 36))
        rect(bx + 14, by - 10, 30, 8, fill=(228, 226, 220))
        rect(bx + 52, by - 7, 8, 5, fill=(52, 52, 56))
    elif kind == "storm":
        grad(x, y, w_, h_, (52, 58, 74), (96, 102, 118))
        for cx, cy, r in [(0.24, 0.30, 26), (0.48, 0.24, 32), (0.74, 0.30, 26)]:
            d.ellipse([s(x + w_ * cx - r), s(y + h_ * cy - r * 0.42),
                       s(x + w_ * cx + r), s(y + h_ * cy + r * 0.42)],
                      fill=(38, 42, 54))
        bolt = [(0.52, 0.38), (0.46, 0.60), (0.52, 0.60), (0.44, 0.86),
                (0.58, 0.56), (0.52, 0.56)]
        d.polygon([(s(x + w_ * px), s(y + h_ * py)) for px, py in bolt],
                  fill=(250, 205, 60))
        rect(x, y + h_ * 0.86, w_, h_ * 0.14, fill=(24, 26, 30))
        for hx in (0.16, 0.40, 0.64, 0.86):
            rect(x + w_ * hx, y + h_ * 0.76, 13, h_ * 0.11, fill=(16, 17, 20))
    elif kind == "parliament":
        grad(x, y, w_, h_, (120, 158, 196), (214, 226, 234))
        sun(x + w_ * 0.84, y + h_ * 0.20, 8)
        cx = x + w_ / 2
        # stepped tower (the Beehive, abstracted) on a base block
        rect(cx - 52, y + h_ * 0.70, 104, h_ * 0.18, fill=(238, 236, 228))
        rect(cx - 30, y + h_ * 0.52, 60, h_ * 0.18, fill=(240, 238, 230))
        rect(cx - 23, y + h_ * 0.38, 46, h_ * 0.14, fill=(242, 240, 232))
        rect(cx - 16, y + h_ * 0.26, 32, h_ * 0.12, fill=(244, 242, 234))
        line(cx, y + h_ * 0.26, cx, y + h_ * 0.12, fill=INK, width=1)
        d.polygon([(s(cx), s(y + h_ * 0.12)), (s(cx + 12), s(y + h_ * 0.155)),
                   (s(cx), s(y + h_ * 0.19))], fill=RED)
        rect(x, y + h_ * 0.88, w_, h_ * 0.12, fill=(84, 110, 74))
    elif kind == "shield":
        grad(x, y, w_, h_, (226, 214, 188), (206, 190, 156))
        cx, cy = x + w_ / 2, y + h_ / 2
        pts = [(cx, cy - 20), (cx + 16, cy - 13), (cx + 16, cy + 4),
               (cx, cy + 22), (cx - 16, cy + 4), (cx - 16, cy - 13)]
        d.polygon([(s(px), s(py)) for px, py in pts], fill=(52, 74, 110))
        sun(cx, cy - 2, 6, fill=(240, 200, 90))
    elif kind == "chart":
        grad(x, y, w_, h_, (238, 234, 222), (226, 218, 198))
        pts = [(0.08, 0.78), (0.30, 0.66), (0.48, 0.70), (0.66, 0.44),
               (0.84, 0.30), (0.94, 0.16)]
        for i in range(len(pts) - 1):
            line(x + w_ * pts[i][0], y + h_ * pts[i][1],
                 x + w_ * pts[i + 1][0], y + h_ * pts[i + 1][1],
                 fill=RED, width=2)
        for px, py in pts:
            sun(x + w_ * px, y + h_ * py, 2.6, fill=RED)
    elif kind == "ship":
        grad(x, y, w_, h_ * 0.6, (126, 168, 198), (196, 216, 228))
        grad(x, y + h_ * 0.6, w_, h_ * 0.4, (40, 84, 110), (26, 56, 78))
        bx, by = x + w_ * 0.16, y + h_ * 0.56
        d.polygon([(s(bx), s(by)), (s(bx + 62), s(by)), (s(bx + 54), s(by + 8)),
                   (s(bx + 8), s(by + 8))], fill=(34, 34, 38))
        for i, c in enumerate([(178, 60, 44), (44, 96, 160), (52, 140, 84)]):
            rect(bx + 10 + i * 15, by - 8, 13, 8, fill=c)
    elif kind == "ballot":
        grad(x, y, w_, h_, (232, 224, 204), (214, 202, 176))
        cx = x + w_ / 2
        rect(cx - 20, y + h_ * 0.44, 40, 24, fill=(250, 248, 242),
             outline=INK, width=1)
        line(cx - 20, y + h_ * 0.56, cx + 20, y + h_ * 0.56, fill=INK, width=1)
        rect(cx - 13, y + h_ * 0.16, 26, 16, fill=(255, 255, 255),
             outline=MUTE, width=1)
        line(cx - 8, y + h_ * 0.16 + 5, cx + 3, y + h_ * 0.16 + 12,
             fill=CHIP_OK, width=2)
        line(cx + 3, y + h_ * 0.16 + 12, cx + 9, y + h_ * 0.16 + 3,
             fill=CHIP_OK, width=2)
    elif kind == "eustars":
        grad(x, y, w_, h_, (26, 52, 110), (44, 78, 150))
        cx, cy, r = x + w_ / 2, y + h_ / 2, min(w_, h_) * 0.30
        for i in range(12):
            a = 2 * math.pi * i / 12 - math.pi / 2
            sun(cx + r * math.cos(a), cy + r * math.sin(a), 2.6,
                fill=(250, 204, 40))
    elif kind == "gasflame":
        grad(x, y, w_, h_, (238, 230, 210), (222, 206, 178))
        flame(x + w_ / 2, y + h_ * 0.52, 1.5, col=(52, 110, 178))
        rect(x + w_ / 2 - 14, y + h_ * 0.78, 28, 3, fill=(90, 90, 96))
    elif kind == "bushfire":
        grad(x, y, w_, h_, (226, 168, 110), (196, 108, 62))
        sun(x + w_ * 0.80, y + h_ * 0.22, 9, fill=(252, 224, 150))
        rect(x, y + h_ * 0.80, w_, h_ * 0.20, fill=(74, 52, 34))
        for tx in (0.14, 0.30, 0.52, 0.70, 0.88):
            line(x + w_ * tx, y + h_ * 0.82, x + w_ * tx, y + h_ * 0.60,
                 fill=(52, 38, 24), width=2)
        flame(x + w_ * 0.40, y + h_ * 0.74, 1.1)
        flame(x + w_ * 0.62, y + h_ * 0.78, 0.8)
    elif kind == "gaza":
        grad(x, y, w_, h_, (214, 198, 172), (188, 168, 140))
        sun(x + w_ * 0.82, y + h_ * 0.20, 8, fill=(250, 220, 150))
        rect(x + w_ * 0.14, y + h_ * 0.42, 20, h_ * 0.40, fill=(168, 152, 128))
        rect(x + w_ * 0.42, y + h_ * 0.32, 26, h_ * 0.50, fill=(178, 162, 136))
        rect(x + w_ * 0.72, y + h_ * 0.48, 16, h_ * 0.34, fill=(160, 144, 120))
        rect(x, y + h_ * 0.82, w_, h_ * 0.18, fill=(120, 104, 84))
    elif kind == "parade":
        grad(x, y, w_, h_, (196, 216, 236), (228, 238, 248))
        for bx, by, r, c in [(0.28, 0.36, 13, (214, 84, 60)),
                             (0.52, 0.28, 16, (240, 170, 60)),
                             (0.76, 0.38, 12, (84, 130, 190))]:
            d.ellipse([s(x + w_ * bx - r), s(y + h_ * by - r),
                       s(x + w_ * bx + r), s(y + h_ * by + r)], fill=c)
            line(x + w_ * bx, y + h_ * by + r, x + w_ * bx, y + h_ * 0.9,
                 fill=MUTE, width=1)
        rect(x, y + h_ * 0.88, w_, h_ * 0.12, fill=(140, 148, 160))
    elif kind == "letter":
        grad(x, y, w_, h_, (234, 226, 206), (218, 206, 182))
        cx, cy = x + w_ / 2, y + h_ / 2
        rect(cx - 22, cy - 13, 44, 26, fill=(252, 250, 244), outline=INK,
             width=1)
        d.polygon([(s(cx - 22), s(cy - 13)), (s(cx + 22), s(cy - 13)),
                   (s(cx), s(cy + 2))], outline=INK, width=max(1, S))
        sun(cx + 15, cy - 7, 3.4, fill=RED)
    elif kind == "market":
        grad(x, y, w_, h_, (30, 44, 66), (48, 70, 100))
        pts = [(0.06, 0.72), (0.26, 0.60), (0.44, 0.64), (0.62, 0.40),
               (0.80, 0.30), (0.94, 0.18)]
        for i in range(len(pts) - 1):
            line(x + w_ * pts[i][0], y + h_ * pts[i][1],
                 x + w_ * pts[i + 1][0], y + h_ * pts[i + 1][1],
                 fill=(92, 220, 140), width=2)
        for gx in (0.2, 0.4, 0.6, 0.8):
            line(x + w_ * gx, y + 4, x + w_ * gx, y + h_ - 4,
                 fill=(70, 92, 120), width=1)
    elif kind == "pumpjack":
        grad(x, y, w_, h_, (232, 206, 160), (214, 178, 128))
        sun(x + w_ * 0.16, y + h_ * 0.22, 8)
        bx, by = x + w_ * 0.30, y + h_ * 0.80
        line(bx, by, bx + 34, by - 22, fill=(60, 54, 48), width=3)
        line(bx + 34, by - 22, bx + 46, by - 10, fill=(60, 54, 48), width=3)
        line(bx + 8, by, bx + 14, by - 18, fill=(60, 54, 48), width=2)
        rect(x, y + h_ * 0.80, w_, h_ * 0.20, fill=(140, 112, 76))
    rect(x, y, w_, h_, outline=(120, 110, 92), width=1)


# ---------------------------------------------------------------- map
# Land test: coarse (lon_min, lon_max, lat_min, lat_max) blocks per continent,
# authored for this page. Projection: lon -180..180, lat 78..-57.
LAND = [
    # North America
    (-168, -140, 60, 72), (-140, -110, 55, 71), (-110, -85, 50, 70),
    (-85, -70, 45, 62), (-100, -85, 40, 55), (-85, -75, 30, 48),
    (-125, -100, 32, 50), (-117, -100, 25, 33), (-100, -90, 25, 30),
    (-97, -90, 16, 22), (-90, -80, 15, 25), (-83, -78, 8, 10),
    # South America
    (-78, -60, 5, 12), (-60, -45, 0, 8), (-50, -35, -5, 0),
    (-45, -35, -15, -5), (-52, -40, -25, -15), (-60, -48, -35, -25),
    (-68, -57, -45, -35), (-72, -65, -55, -45),
    # Europe + UK
    (-10, 0, 43, 50), (-10, 5, 50, 58), (0, 20, 45, 55), (5, 25, 55, 60),
    (10, 30, 58, 66), (20, 40, 60, 68), (0, 10, 36, 44), (10, 20, 38, 46),
    (20, 30, 40, 48), (-5, 0, 53, 56), (-3, 1, 50, 53),
    # Africa + Madagascar
    (-10, 20, 30, 36), (-18, 0, 15, 30), (0, 20, 15, 32), (20, 35, 28, 32),
    (10, 30, 5, 15), (20, 40, 10, 25), (30, 45, 0, 12), (35, 50, -5, 5),
    (25, 35, -10, 0), (15, 30, -20, -10), (12, 22, -30, -20),
    (18, 28, -34, -28), (45, 51, -12, -16),
    # Asia
    (30, 60, 55, 66), (40, 80, 60, 70), (60, 100, 65, 75),
    (80, 120, 68, 76), (100, 140, 70, 77), (120, 160, 66, 73),
    (140, 180, 60, 70), (160, 180, 52, 62), (40, 60, 45, 58),
    (60, 90, 48, 58), (90, 120, 48, 55), (110, 135, 45, 54),
    (35, 50, 38, 46), (45, 60, 25, 40), (50, 60, 24, 30), (55, 75, 35, 45),
    (70, 90, 35, 48), (85, 100, 30, 42), (95, 110, 28, 40),
    (100, 122, 20, 35), (108, 118, 10, 20), (120, 130, 30, 40),
    (127, 140, 33, 42), (130, 137, 31, 34), (137, 141, 34, 38),
    (140, 142, 38, 42), (141, 143, 42, 45), (95, 105, 5, 15),
    (100, 110, 12, 20), (75, 88, 20, 28), (72, 80, 8, 20), (80, 88, 12, 22),
    # Indonesia
    (95, 110, -2, 3), (110, 125, -3, 0), (118, 132, -4, -1),
    (130, 141, -4, -2),
    # Australia + New Zealand
    (113, 130, -22, -12), (130, 145, -28, -18), (140, 150, -38, -28),
    (145, 150, -38, -34), (113, 122, -34, -28),
    (172, 178, -38, -34), (167, 172, -45, -40),
]


def is_land(lon, lat):
    return any(a <= lon <= b and c <= lat <= dd for a, b, c, dd in LAND)


def lonlat_to_xy(lon, lat, x, y, w_, h_):
    px = x + (lon + 180) / 360.0 * w_
    py = y + (78 - lat) / 135.0 * h_
    return px, py


def draw_map(x, y, w_, h_, pins):
    rect(x, y, w_, h_, fill=(238, 232, 216), outline=(120, 110, 92), width=1)
    cols, rows = 108, 30
    cw, ch = w_ / cols, h_ / rows
    for ri in range(rows):
        lat = 78 - (ri + 0.5) * 135.0 / rows
        for ci in range(cols):
            lon = -180 + (ci + 0.5) * 360.0 / cols
            if is_land(lon, lat):
                cx = x + (ci + 0.5) * cw
                cy = y + (ri + 0.5) * ch
                r = min(cw, ch) * 0.32
                d.ellipse([s(cx - r), s(cy - r), s(cx + r), s(cy + r)],
                          fill=(176, 166, 144))
    f = F(SANS_B, 8)
    for num, lon, lat in pins:
        px, py = lonlat_to_xy(lon, lat, x, y, w_, h_)
        r = 7.5
        d.ellipse([s(px - r), s(py - r), s(px + r), s(py + r)], fill=RED,
                  outline=(255, 255, 255), width=max(1, S))
        text(px, py - 4.6, str(num), f, fill=(255, 255, 255), anchor="ma")


# ---------------------------------------------------------------- page
MX = 28           # side margin
CW = 1024 - 2 * MX

# count band
rect(0, 0, 1024, 30, fill=BAND)
text_c(512, 8.5, "33 STORIES  -  7 REGIONS  -  EVERY ONE DATED FRIDAY 27 NOVEMBER 2026",
       F(SANS_B, 12), fill=(245, 240, 228))

# masthead
text_c(512, 40, "THE FRIDAY LEDGER", F(SERIF_B, 55), fill=INK)
text_c(512, 99, "Friday, the twenty-seventh of November, two thousand and twenty-six",
       F(SERIF, 14.5), fill=MUTE)
line(MX, 122, 1024 - MX, 122, fill=INK, width=2)
line(MX, 125, 1024 - MX, 125, fill=INK, width=1)

# strapline
sl = wrap(stories.STRAPLINE, F(SANS_B, 11.5), CW - 20)
for i, ln in enumerate(sl[:2]):
    text_c(512, 131 + i * 15, ln, F(SANS_B, 11.5), fill=(60, 40, 30))

# stat strip
sy = 162
cellw = CW / 6
line(MX, sy, 1024 - MX, sy, fill=RULE, width=1)
for i, (num, cap) in enumerate(stories.STATS):
    cx = MX + cellw * i
    text_c(cx + cellw / 2, sy + 5, num, F(SERIF_B, 22), fill=RED)
    for j, ln in enumerate(wrap(cap, F(SANS_B, 8.4), cellw - 12)[:2]):
        text_c(cx + cellw / 2, sy + 33 + j * 10.5, ln, F(SANS_B, 8.4), fill=MUTE)
    if i:
        line(cx, sy + 4, cx, sy + 46, fill=(196, 186, 164), width=1)
line(MX, sy + 50, 1024 - MX, sy + 50, fill=RULE, width=1)

# region bar
ry = 218
rect(MX, ry, CW, 24, fill=BAND)
parts = [f"{name} {n}" for name, n in stories.REGIONS]
joined = "      -      ".join(parts)
text_c(512, ry + 6, joined, F(SANS_B, 11), fill=(245, 240, 228))

# timeline
ty = 250
text(MX, ty, "FRIDAY ON THE WIRES", F(SANS_B, 9.5), fill=RED)
tlw = CW / 6
for i, (when, what) in enumerate(stories.TIMELINE):
    cx = MX + tlw * i
    text(cx + 2, ty + 13, when, F(SANS_B, 9), fill=INK)
    for j, ln in enumerate(wrap(what, F(SANS, 8.8), tlw - 8)[:2]):
        text(cx + 2, ty + 25 + j * 10.5, ln, F(SANS, 8.8), fill=MUTE)

# heroes
hy = 300
hw = (CW - 24) / 3
for i, hero in enumerate(stories.HEROES):
    hx = MX + i * (hw + 12)
    rect(hx, hy, hw, 200, fill=(252, 249, 242), outline=RULE, width=1)
    scene(hero["scene"], hx + 8, hy + 8, hw - 16, 78)
    text(hx + 10, hy + 92, hero["region"], F(SANS_B, 8.6), fill=GOLD)
    chip(hx + hw - 62, hy + 90, hero["chip"])
    yy = hy + 108
    for ln in wrap(hero["headline"], F(SERIF_B, 16.5), hw - 20)[:2]:
        text(hx + 10, yy, ln, F(SERIF_B, 16.5), fill=INK)
        yy += 20
    yy += 2
    for ln in wrap(hero["summary"], F(SANS, 9.8), hw - 20)[:3]:
        text(hx + 10, yy, ln, F(SANS, 9.8), fill=(52, 47, 40))
        yy += 12.5
    text(hx + 10, hy + 184, hero["source"].upper(), F(SANS_B, 8.4), fill=MUTE)

# pictured cards
cy0 = 508
text(MX, cy0, "TWELVE MORE FRAMES FROM FRIDAY", F(SANS_B, 9.5), fill=RED)
line(MX, cy0 + 14, 1024 - MX, cy0 + 14, fill=RULE, width=1)
cardw = (CW - 18) / 4
cardh = 70
for i, card in enumerate(stories.CARDS):
    cx = MX + (i % 4) * (cardw + 6)
    cyy = cy0 + 20 + (i // 4) * (cardh + 6)
    rect(cx, cyy, cardw, cardh, fill=(252, 249, 242), outline=(150, 140, 118),
         width=1)
    scene(card["scene"], cx + 5, cyy + 8, 54, 54)
    tx = cx + 66
    yy = cyy + 5
    for ln in wrap(card["headline"], F(SERIF_B, 10.6), cardw - 72)[:2]:
        text(tx, yy, ln, F(SERIF_B, 10.6), fill=INK)
        yy += 12.5
    for ln in wrap(card["summary"], F(SANS, 8.8), cardw - 72)[:2]:
        text(tx, yy, ln, F(SANS, 8.8), fill=(52, 47, 40))
        yy += 10.5
    srcline = card["source"].upper()
    if card["chip"]:
        srcline += "  -  " + card["chip"]
    text(tx, cyy + cardh - 12, srcline, F(SANS_B, 8.2), fill=MUTE)

# map + date check
my = 756
text(MX, my, "WHERE FRIDAY HAPPENED - PINS KEYED TO THE PICTURED STORIES",
     F(SANS_B, 9.5), fill=RED)
pins = [(h["num"], h["pin"][0], h["pin"][1]) for h in stories.HEROES]
pins += [(c["num"], c["pin"][0], c["pin"][1]) for c in stories.CARDS]
draw_map(MX, my + 14, 540, 112, pins)

dcx = MX + 556
text(dcx, my, "DATE CHECK", F(SANS_B, 9.5), fill=RED)
rect(dcx, my + 14, 1024 - MX - dcx, 112, fill=(238, 232, 216),
     outline=RULE, width=1)
text(dcx + 10, my + 21, "FAMOUS - BUT NOT FRIDAY. LEFT OUT ON PURPOSE:",
     F(SANS_B, 8.6), fill=INK)
yy = my + 38
for entry in stories.DATE_CHECK:
    text(dcx + 10, yy, "- " + entry, F(SANS, 8.8), fill=(52, 47, 40))
    yy += 14.5

# also on friday
ay = 890
text(MX, ay, "ALSO ON FRIDAY 27 NOVEMBER", F(SANS_B, 9.5), fill=RED)
line(MX, ay + 14, 1024 - MX, ay + 14, fill=RULE, width=1)
colw = CW / 2
for i, (num, tag, txt_, src, fc) in enumerate(stories.ALSO):
    cx = MX + (i % 2) * colw
    yy = ay + 20 + (i // 2) * 10.2
    label = f"{num}. {tag} - "
    text(cx + 2, yy, label, F(SANS_B, 9), fill=INK)
    off = tw(label, F(SANS_B, 9))
    body = txt_ + f"  ({src})"
    if fc:
        body += "  [FC]"
    text(cx + 2 + off, yy, body, F(SANS, 9), fill=(52, 47, 40))

# footer
line(MX, 1002, 1024 - MX, 1002, fill=INK, width=1)
text_c(512, 1007, stories.FOOTER, F(SANS, 8.4), fill=MUTE)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
