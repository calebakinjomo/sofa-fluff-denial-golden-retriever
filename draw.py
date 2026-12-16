#!/usr/bin/env python3
"""Draw 'Sofa Fluff Denial' — golden retriever amid exploded sofa fluff.

Local-only drawing script (Pillow). Renders at 2x and downsamples to a
crisp 1024x1024 entry.png. The grader never runs this file; main.py embeds
the rendered PNG as base64 and is stdlib-only.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2                      # supersample factor
W = H = 1024
SEED = 20261216
rng = random.Random(SEED)

OUT = "entry.png"

# palette
WALL_TOP = (249, 235, 201)
WALL_BOT = (238, 214, 160)
FLOOR = (183, 124, 66)
FLOOR_DK = (163, 108, 54)
BASE = (136, 88, 44)
RUG = (198, 108, 72)
RUG_IN = (233, 170, 126)
RUG_LN = (136, 72, 44)
SOFA = (46, 106, 101)
SOFA_DK = (34, 82, 78)
SOFA_LT = (66, 134, 127)
CUSH = (62, 138, 130)
CUSH_DK = (46, 110, 104)
FOAM = (246, 240, 225)
SPRING = (150, 156, 162)
SPRING_DK = (108, 114, 120)
FLUFF = (255, 255, 255)
FLUFF_SH = (231, 223, 207)
GOLD = (233, 168, 59)
GOLD_DK = (190, 124, 28)
GOLD_LT = (248, 221, 155)
CREAM = (251, 235, 192)
NOSE = (72, 42, 24)
EYE = (40, 24, 14)
INK = (72, 42, 24)
SKY = (176, 214, 234)
SKY_LT = (216, 237, 247)
CURTAIN = (196, 82, 60)
WOOD = (118, 82, 48)

img = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 255))
d = ImageDraw.Draw(img)
# soft-shadow layer, composited at the end
sh_img = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
sh = ImageDraw.Draw(sh_img)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return (sc(x0), sc(y0), sc(x1), sc(y1))


def el(cxy, rx, ry, fill, outline=None, width=1):
    cx, cy = cxy
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry),
              fill=fill, outline=outline, width=sc(width))


def circ(cxy, r, fill, outline=None, width=1):
    el(cxy, r, r, fill, outline, width)


def poly(pts, fill, outline=None, width=1):
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill)
    if outline:
        pts2 = pts + [pts[0]]
        d.line([(sc(x), sc(y)) for x, y in pts2], fill=outline,
               width=sc(width), joint="curve")


def rect(x0, y0, x1, y1, fill):
    d.rectangle(box(x0, y0, x1, y1), fill=fill)


def line(p0, p1, fill, width=1):
    d.line([sc(p0[0]), sc(p0[1]), sc(p1[0]), sc(p1[1])],
           fill=fill, width=sc(width))


def arc(cxy, r, a0, a1, fill, width=1):
    cx, cy = cxy
    d.arc(box(cx - r, cy - r, cx + r, cy + r), a0, a1,
          fill=fill, width=sc(width))


def shadow_el(cxy, rx, ry, alpha=70):
    cx, cy = cxy
    sh.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry),
               fill=(60, 35, 15, alpha))


def vgrad(y0, y1, c0, c1):
    n = y1 - y0
    for y in range(y0, y1):
        t = (y - y0) / max(1, n)
        c = tuple(int(c0[k] + (c1[k] - c0[k]) * t) for k in range(3))
        # paint a full S-pixel-tall row (supersampled canvas)
        d.rectangle([0, sc(y), sc(W) - 1, sc(y) + S - 1], fill=c + (255,))


def fluff_puff(cx, cy, r, outline=True):
    """White stuffing puff: cluster of overlapping circles, cloud-like."""
    # soft drop shadow
    sh.ellipse(box(cx - r * 0.9, cy - r * 0.55, cx + r * 0.9, cy + r * 0.95),
               fill=(120, 100, 70, 60))
    circ((cx, cy), r, FLUFF_SH)
    for _ in range(12):
        a = rng.uniform(0, 2 * math.pi)
        dist = rng.uniform(0, r * 0.62)
        rr = r * rng.uniform(0.42, 0.62)
        circ((int(cx + dist * math.cos(a)),
              int(cy + dist * math.sin(a) * 0.85)), int(rr), FLUFF)
    circ((int(cx - r * 0.30), int(cy - r * 0.35)), int(r * 0.40), FLUFF)
    # faint grey under-edge for depth, no speckles
    arc((cx, cy), int(r * 0.82), 30, 150, FLUFF_SH, 3)


# ------------------------------------------------------------------ room
vgrad(0, 660, WALL_TOP, WALL_BOT)
vgrad(660, 1024, FLOOR, (148, 94, 42))
rect(0, 640, 1024, 664, BASE)
for y in (730, 800, 872, 946):
    rect(0, y, 1024, y + 3, FLOOR_DK)
for x in range(0, 1024, 170):
    rect(x, 664, x + 3, 1024, FLOOR_DK)

# window, left, with red curtains and a sunny sky
rect(52, 56, 300, 356, WOOD)
rect(64, 68, 288, 344, SKY_LT)
rect(64, 68, 288, 200, SKY)
circ((238, 118), 34, (255, 236, 150))
circ((238, 118), 25, (255, 245, 195))
el((120, 300), 60, 15, FLUFF)
el((205, 322), 70, 13, FLUFF)
rect(174, 68, 180, 344, WOOD)
rect(64, 196, 288, 200, WOOD)
poly([(40, 40), (92, 40), (84, 372), (36, 372)], CURTAIN)
poly([(304, 40), (352, 40), (356, 372), (308, 372)], CURTAIN)

# framed landscape picture, right wall
rect(742, 84, 962, 300, WOOD)
rect(756, 98, 948, 286, (232, 222, 190))
rect(756, 98, 948, 210, SKY)
circ((890, 140), 22, (255, 236, 150))
poly([(756, 286), (820, 190), (884, 286)], (120, 160, 110))
poly([(830, 286), (906, 176), (948, 286)], (90, 135, 88))

# rug
el((512, 918), 430, 118, RUG)
el((512, 918), 396, 100, RUG_IN)
d.ellipse(box(512 - 396, 918 - 100, 512 + 396, 918 + 100),
          outline=RUG_LN, width=sc(5))
el((512, 918), 300, 66, RUG)
d.ellipse(box(512 - 300, 918 - 66, 512 + 300, 918 + 66),
          outline=RUG_LN, width=sc(4))

# ------------------------------------------------------------------ sofa
# back + arms
rect(70, 392, 954, 640, SOFA)
rect(70, 392, 954, 412, SOFA_LT)
el((290, 500), 130, 92, SOFA_LT)
el((734, 500), 130, 92, SOFA_LT)
circ((290, 500), 9, SOFA_DK)
circ((734, 500), 9, SOFA_DK)
poly([(70, 470), (196, 470), (196, 700), (70, 700)], SOFA)
poly([(828, 470), (954, 470), (954, 700), (828, 700)], SOFA)
el((133, 470), 63, 26, SOFA_LT)
el((891, 470), 63, 26, SOFA_LT)
rect(70, 640, 954, 700, SOFA_DK)
rect(96, 700, 130, 730, (88, 58, 28))
rect(894, 700, 928, 730, (88, 58, 28))

# left seat cushion — intact
poly([(200, 560), (500, 560), (500, 660), (200, 660)], CUSH)
el((350, 560), 150, 18, CUSH_DK)
rect(200, 560, 500, 572, (84, 158, 150))
circ((350, 612), 8, CUSH_DK)

# right seat cushion — EXPLODED: the rip is the middle of the sofa, torn
# shell, foam, springs, a peeled-back fabric flap, and stuffing bursting
# OUT of the tear (not just piled beside it). Kept clear of the dog's
# head/body so the wreck reads at a glance.
poly([(540, 566), (670, 556), (770, 580), (825, 620), (805, 690),
      (660, 706), (540, 668)], CUSH)
# jagged foam tear across the middle of the cushion, wider and taller
poly([(610, 556), (690, 574), (740, 560), (800, 600), (820, 640),
      (790, 680), (730, 660), (710, 700), (650, 706), (620, 660),
      (580, 648), (596, 600)], FOAM, outline=(205, 196, 176), width=3)
# peeled-back torn fabric flap curling up off the top of the rip,
# foam underside showing (kept clear of the air-burst puffs above it)
poly([(640, 576), (696, 534), (752, 556), (722, 592), (664, 590)],
     SOFA_DK)
poly([(652, 572), (696, 544), (740, 562), (714, 584), (668, 582)],
     CUSH)
# hanging ripped flap off the front edge
poly([(560, 660), (640, 690), (680, 730), (620, 760), (548, 720)],
     SOFA_DK)
poly([(560, 660), (640, 690), (680, 730), (640, 748), (566, 700)],
     CUSH)
# exposed springs: thick zigzag coils bursting from the tear
for (sx, sy) in [(700, 620), (760, 650), (690, 676)]:
    pts = []
    for k in range(7):
        pts.append((sx + k * 12 - 36, sy + (11 if k % 2 == 0 else -11)))
    d.line([(sc(x), sc(y)) for x, y in pts], fill=SPRING_DK,
           width=sc(6), joint="curve")
    circ((sx - 36, sy), 7, SPRING_DK)
    circ((sx + 36, sy), 7, SPRING_DK)
# stuffing bursting OUT of the rip — two small puffs at the tear's edges
# so the foam and springs stay visible in the middle
fluff_puff(676, 570, 18)
fluff_puff(742, 692, 20)

# ------------------------------------------------------- fluff burst (air)
burst = [(820, 420, 74), (880, 500, 66), (760, 340, 60), (900, 380, 56),
         (700, 300, 52), (830, 260, 48), (940, 470, 52), (640, 380, 44),
         (760, 470, 58), (870, 580, 60), (950, 560, 44)]
for (bx, by, br) in burst:
    fluff_puff(bx, by, br)
for (bx, by, br) in [(300, 300, 26), (240, 380, 20), (380, 250, 18),
                      (160, 470, 22), (430, 320, 15)]:
    fluff_puff(bx, by, br)

# ------------------------------------------------------------------- dog
# tail sweeping up at the dog's right side, fluffy tip on the end
poly([(646, 902), (700, 884), (748, 844), (772, 802), (748, 784),
      (716, 820), (668, 852), (640, 874)], GOLD, outline=GOLD_DK, width=3)
fluff_puff(764, 790, 24)
# sitting body, chest out
el((512, 800), 168, 200, GOLD, outline=GOLD_DK, width=3)
el((512, 830), 150, 170, GOLD_LT)
el((512, 800), 96, 150, CREAM)
# haunch shading (soft, low contrast)
el((398, 884), 52, 58, (206, 142, 40))
el((626, 884), 52, 58, (206, 142, 40))
# front legs, straight down, paws together
poly([(452, 780), (496, 780), (492, 930), (448, 930)], GOLD)
poly([(528, 780), (572, 780), (576, 930), (532, 930)], GOLD)
el((470, 936), 44, 26, GOLD_LT, outline=GOLD_DK, width=3)
el((554, 936), 44, 26, GOLD_LT, outline=GOLD_DK, width=3)
for tx in (462, 478, 546, 562):
    line((tx, 920), (tx, 952), GOLD_DK, 3)

# floppy ears — long, clearly hanging down the sides of the head, darker
# golden; drawn before the head so they tuck behind its top edge and read
# as floppy flaps rather than head bumps
poly([(344, 384), (400, 370), (428, 436), (418, 556), (378, 622),
      (322, 566), (306, 452)], GOLD_DK)
poly([(680, 384), (624, 370), (596, 436), (606, 556), (646, 622),
      (702, 566), (718, 452)], GOLD_DK)
poly([(358, 396), (396, 384), (414, 444), (404, 548), (372, 598),
      (336, 548), (324, 458)], (214, 146, 44))
poly([(666, 396), (628, 384), (610, 444), (620, 548), (652, 598),
      (688, 548), (700, 458)], (214, 146, 44))
# ear fur strokes along the hanging edge
line((340, 480), (330, 540), GOLD_DK, 4)
line((684, 480), (694, 540), GOLD_DK, 4)

# head
el((512, 470), 152, 138, GOLD, outline=GOLD_DK, width=3)
el((404, 545), 44, 52, GOLD_LT)
el((620, 545), 44, 52, GOLD_LT)
# muzzle — bigger, rounder cream snout with more shape
el((512, 554), 100, 68, CREAM)
el((512, 572), 76, 44, (253, 242, 210))
# nose
poly([(484, 512), (540, 512), (526, 542), (498, 542)], NOSE)
circ((512, 516), 10, NOSE)
el((506, 510), 8, 5, (120, 80, 60))
# philtrum + sheepish little smile (bottom arc = smile, not frown)
line((512, 542), (512, 568), NOSE, 4)
arc((512, 568), 36, 20, 160, NOSE, 5)
# muzzle shading: soft lower edge so the snout reads as a shape, not a disc
arc((512, 554), 84, 25, 155, (214, 182, 140), 4)
# big innocent eyes — pupils slid to the side, looking AWAY from the mess
el((452, 452), 34, 38, FLUFF, outline=GOLD_DK, width=2)
el((572, 452), 34, 38, FLUFF, outline=GOLD_DK, width=2)
circ((470, 452), 15, EYE)
circ((590, 452), 15, EYE)
circ((475, 447), 5, FLUFF)
circ((595, 447), 5, FLUFF)
# raised, worried-innocent eyebrows
line((424, 402), (478, 392), GOLD_DK, 7)
line((546, 392), (600, 402), GOLD_DK, 7)
# blush
el((420, 540), 22, 12, (240, 150, 110))
el((604, 540), 22, 12, (240, 150, 110))
# soft golden forehead tuft (three short strokes, no spike)
line((500, 340), (508, 314), GOLD_DK, 6)
line((512, 338), (512, 310), GOLD_DK, 6)
line((524, 340), (516, 314), GOLD_DK, 6)

# fluff stuck ON the dog — the giveaway: one clear tuft stuck on the
# left ear, plus the head-top tuft and a few specks
fluff_puff(560, 348, 26)
fluff_puff(352, 500, 30)
fluff_puff(540, 500, 12)
fluff_puff(470, 700, 20)
fluff_puff(600, 760, 16)

# ------------------------------------------- fluff piles + drifting puffs
for (bx, by, br) in [(180, 760, 46), (250, 800, 56), (120, 830, 40),
                      (856, 826, 48), (900, 850, 46), (760, 880, 38),
                      (300, 900, 30), (700, 930, 34)]:
    fluff_puff(bx, by, br)
fluff_puff(133, 452, 30)
fluff_puff(891, 448, 24)
for (bx, by, br) in [(330, 620, 14), (680, 250, 13), (950, 300, 15),
                      (120, 580, 12), (560, 200, 12), (440, 180, 10)]:
    fluff_puff(bx, by, br)

# ground shadow under the dog
shadow_el((512, 962), 190, 26, alpha=70)

# ---------------------------------------------------------------- caption
caption = "It wasn't me."
font = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sc(40))
bbox = d.textbbox((0, 0), caption, font=font)
tw = bbox[2] - bbox[0]
th = bbox[3] - bbox[1]
cx = (sc(W) - tw) // 2
cy = sc(978)
d.rounded_rectangle([cx - sc(18), cy - sc(12),
                     cx + tw + sc(18), cy + th + sc(12)],
                    radius=sc(14), fill=(253, 244, 222, 255),
                    outline=(180, 150, 100, 255), width=sc(3))
d.text((cx, cy), caption, font=font, fill=INK + (255,))

# ------------------------------------------------------------- composite
sh_img = sh_img.filter(ImageFilter.GaussianBlur(sc(6)))
img = Image.alpha_composite(img, sh_img)
img = img.convert("RGB").resize((W, H), Image.LANCZOS)
img.save(OUT, "PNG", optimize=True)
print("saved", OUT, img.size)
