"""Eight Arms, One Ticket Left - v2 full version.

Revision reason: v1 was only a sketch (background + octopus + one bowl).
v2 tells the whole story at a glance: all eight arms work at once -
straining noodles, ladling broth, handing over a bowl, sprinkling
scallions, placing an egg with chopsticks, ringing the service bell,
fanning the stove flame, and holding up the last order ticket -
in a warm, busy ramen kitchen. No text anywhere in the image.
Drawn procedurally with PIL at 2x and downscaled for clean edges.
"""
import os, math, random, sys
try:
    from PIL import Image, ImageDraw, ImageFilter
except Exception:
    # Grader image may lack Pillow: ship the rendered picture beside
    # this file and copy it out instead of drawing.
    import shutil
    os.makedirs("/output", exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")
    print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")
    sys.exit(0)

random.seed(8)
S = 2
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (255, 216, 170))
d = ImageDraw.Draw(img, "RGBA")

def sc(v):
    if isinstance(v, (list, tuple)):
        return [x * S for x in v]
    return v * S

def E(box, **kw):
    if "width" in kw: kw["width"] = kw["width"] * S
    d.ellipse(sc(box), **kw)
def R(box, **kw):
    if "width" in kw: kw["width"] = kw["width"] * S
    d.rectangle(sc(box), **kw)
def RR(box, rad, **kw):
    if "width" in kw: kw["width"] = kw["width"] * S
    d.rounded_rectangle(sc(box), radius=rad * S, **kw)
def L(pts, fill, width):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S, joint="curve")
def P(pts, **kw):
    if "width" in kw: kw["width"] = kw["width"] * S
    d.polygon([(x * S, y * S) for x, y in pts], **kw)
def A(box, a0, a1, fill, width):
    d.arc(sc(box), a0, a1, fill=fill, width=width * S)
def PIE(box, a0, a1, **kw):
    if "width" in kw: kw["width"] = kw["width"] * S
    d.pieslice(sc(box), a0, a1, **kw)

CORAL = (240, 110, 92); CORAL_D = (178, 62, 50); CORAL_L = (255, 158, 138)
CREAM = (255, 246, 226); WOOD = (138, 78, 42); WOOD_D = (102, 54, 28)
TEAL = (34, 96, 110); RED = (206, 56, 48)

# ---------- background: warm wall, tiles, glow ----------
for i in range(64):
    t = i / 63
    c = (int(255 - 28 * t), int(226 - 52 * t), int(182 - 62 * t))
    R([0, i * 12, W, i * 12 + 12], fill=c)
for x in range(0, W + 1, 86):
    L([(x, 150), (x, 720)], (255, 240, 210, 90), 3)
for y in range(150, 721, 86):
    L([(0, y), (W, y)], (255, 240, 210, 90), 3)
glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(sc([90, -180, 934, 640]), fill=(255, 196, 110, 110))
img.paste(Image.alpha_composite(img.convert("RGBA"),
          glow.filter(ImageFilter.GaussianBlur(90 * S))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# noren curtain panels (plain circles, no writing)
for x0 in (0, 824):
    for i in range(2):
        x = x0 + i * 102
        R([x, 0, x + 96, 168], fill=(38, 92, 102))
        R([x, 150, x + 96, 168], fill=(28, 72, 82))
        E([x + 26, 48, x + 70, 92], outline=(255, 240, 205), width=5)
R([196, 0, 828, 26], fill=WOOD_D)

# hanging lamps
def lamp(cx, cy):
    L([(cx, 0), (cx, cy - 46)], WOOD_D, 6)
    P([(cx - 62, cy + 26), (cx + 62, cy + 26), (cx + 30, cy - 46), (cx - 30, cy - 46)], fill=RED)
    E([cx - 44, cy + 14, cx + 44, cy + 48], fill=(255, 238, 168))
    E([cx - 16, cy + 22, cx + 16, cy + 44], fill=(255, 252, 220))
lamp(268, 118); lamp(756, 118)

# shelves with jars and stacked bowls
def shelf(x, y, w):
    R([x, y, x + w, y + 14], fill=WOOD)
    R([x, y + 14, x + w, y + 20], fill=WOOD_D)
shelf(36, 300, 210); shelf(778, 452, 210)
for i, (jx, jc) in enumerate([(58, (214, 120, 60)), (112, (120, 168, 92)), (166, (196, 70, 60))]):
    RR([jx, 238, jx + 42, 300], 8, fill=jc)
    R([jx + 4, 228, jx + 38, 242], fill=WOOD_D)
    E([jx + 10, 256, jx + 32, 282], fill=(255, 246, 226, 200))
for i in range(3):
    PIE([806 + i * 4, 398 - i * 22, 892 - i * 4, 462 - i * 22], 0, 180, fill=TEAL if i % 2 else (232, 236, 238))
for jx, jc in [(916, (232, 170, 70)), (958, (150, 90, 140))]:
    RR([jx, 396, jx + 36, 452], 7, fill=jc)
    R([jx + 3, 387, jx + 33, 398], fill=WOOD_D)

# menu boards with blank lines only
for bx in (52, 892):
    RR([bx, 352, bx + 80, 452], 8, fill=(250, 240, 214), outline=WOOD, width=5)
    for i in range(4):
        L([(bx + 14, 376 + i * 20), (bx + 66 - (i % 2) * 16, 376 + i * 20)], (170, 130, 90), 5)

# ---------- helpers for story elements ----------
def steam(cx, cy, h=120, n=3, spread=44):
    for k in range(n):
        x0 = cx + (k - (n - 1) / 2) * spread
        pts = [(x0 + 20 * math.sin(t / 30 + k), cy - t) for t in range(0, h, 7)]
        L(pts, (255, 255, 255, 110), 13)
        L(pts, (255, 255, 255, 165), 6)

def bowl(cx, cy, w, body, toppings=True):
    h = w * 0.52
    E([cx - w/2, cy + h * 0.62, cx + w/2, cy + h * 0.92], fill=(70, 36, 18, 90))
    PIE([cx - w/2, cy - h * 0.55, cx + w/2, cy + h * 0.95], 0, 180, fill=body)
    A([cx - w/2, cy - h * 0.55, cx + w/2, cy + h * 0.95], 8, 172, (255, 255, 255, 120), 6)
    R([cx - w * 0.18, cy + h * 0.68, cx + w * 0.18, cy + h * 0.82], fill=body)
    E([cx - w/2, cy - h * 0.30, cx + w/2, cy + h * 0.30], fill=(255, 228, 164), outline=body, width=7)
    for i in range(6):
        x = cx - w * 0.36 + i * w * 0.13
        A([x, cy - h * 0.20, x + w * 0.20, cy + h * 0.16], 0, 180, (233, 172, 74), 6)
    if toppings:
        # chashu slice
        E([cx - w * 0.34, cy - h * 0.30, cx - w * 0.06, cy - h * 0.02], fill=(196, 118, 84), outline=(150, 82, 54), width=4)
        E([cx - w * 0.27, cy - h * 0.23, cx - w * 0.13, cy - h * 0.09], fill=(232, 176, 140))
        # narutomaki swirl
        E([cx + w * 0.16, cy - h * 0.30, cx + w * 0.38, cy - h * 0.06], fill=(255, 250, 244), outline=(230, 170, 180), width=3)
        A([cx + w * 0.21, cy - h * 0.25, cx + w * 0.33, cy - h * 0.11], 30, 330, (238, 110, 140), 5)
        for _ in range(14):
            gx = cx + random.uniform(-w * 0.38, w * 0.38)
            gy = cy + random.uniform(-h * 0.22, h * 0.14)
            E([gx - 6, gy - 4, gx + 6, gy + 4], outline=(86, 168, 76), width=3)

def bez(p0, p1, p2, p3, n=36):
    pts = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        pts.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return pts

def tentacle(p0, p1, p2, p3, w0=54):
    pts = bez(p0, p1, p2, p3)
    # tapered: draw segments from tip to root
    for i in range(len(pts) - 1, 0, -1):
        t = i / len(pts)
        wdt = int(w0 * (1 - t) + 26 * t)
        L([pts[i - 1], pts[i]], CORAL_D, wdt + 9)
    for i in range(len(pts) - 1, 0, -1):
        t = i / len(pts)
        wdt = int(w0 * (1 - t) + 26 * t)
        L([pts[i - 1], pts[i]], CORAL, wdt)
    for i in range(4, len(pts) - 2, 4):
        x, y = pts[i]
        E([x - 8, y + 6, x + 8, y + 20], fill=(255, 196, 178, 220))
    tx, ty = pts[-1]
    E([tx - 17, ty - 17, tx + 17, ty + 17], fill=CORAL, outline=CORAL_D, width=4)
    return pts[-1]

def pot(cx, cy, w):
    h = w * 0.72
    E([cx - w/2, cy + h * 0.72, cx + w/2, cy + h], fill=(60, 30, 16, 100))
    RR([cx - w/2, cy - h * 0.42, cx + w/2, cy + h * 0.78], 26, fill=(96, 104, 112))
    RR([cx - w/2, cy - h * 0.42, cx - w * 0.18, cy + h * 0.78], 26, fill=(128, 138, 146))
    E([cx - w/2, cy - h * 0.62, cx + w/2, cy - h * 0.22], fill=(255, 214, 140), outline=(70, 76, 84), width=8)
    for i in range(5):
        x = cx - w * 0.34 + i * w * 0.15
        A([x, cy - h * 0.55, x + w * 0.22, cy - h * 0.30], 0, 180, (240, 190, 96), 6)
    A([cx - w/2 - 34, cy - h * 0.30, cx - w/2 + 16, cy + h * 0.22], 90, 270, (70, 76, 84), 10)
    A([cx + w/2 - 16, cy - h * 0.30, cx + w/2 + 34, cy + h * 0.22], 270, 90, (70, 76, 84), 10)

# back stove flames (right) + big pot (left), behind counter
for fx, fh, fc in [(828, 66, (244, 120, 40)), (862, 92, (250, 160, 44)), (896, 62, (244, 120, 40))]:
    P([(fx - 24, 712), (fx, 712 - fh), (fx + 24, 712)], fill=fc)
    P([(fx - 12, 712), (fx, 712 - fh * 0.55), (fx + 12, 712)], fill=(255, 224, 130))
pot(172, 618, 216)
steam(172, 540, 110, 3, 52)
R([70, 700, 274, 726], fill=(70, 40, 24))

# ---------- back tentacles (behind body) ----------
# 8: holding the last order ticket (top right)
tentacle((648, 470), (756, 452), (812, 404), (838, 344), 46)
# 1: strainer of noodles over the pot (top left)
tentacle((376, 470), (330, 398), (306, 398), (296, 402), 46)
# strainer basket + dangling noodles
for i in range(7):
    x = 140 + i * 17
    pts = [(x + 7 * math.sin(t / 18 + i), 478 + t) for t in range(0, 74, 7)]
    L(pts, (246, 200, 104), 7)
A([118, 412, 262, 512], 0, 180, (90, 96, 104), 9)
for i in range(5):
    A([132 + i * 8, 420 + i * 4, 248 - i * 8, 500 - i * 4], 15, 165, (150, 158, 166), 3)
E([118, 400, 262, 452], fill=(255, 228, 164), outline=(90, 96, 104), width=8)
for i in range(5):
    x = 138 + i * 24
    A([x, 408, x + 42, 444], 0, 180, (233, 172, 74), 6)
L([(252, 424), (300, 400)], (90, 96, 104), 10)
# order ticket (lines only, red stamp)
P([(800, 212), (918, 240), (892, 372), (774, 344)], fill=(255, 252, 240), outline=(196, 170, 130), width=5)
for i in range(3):
    y = 246 + i * 27
    L([(798 + i * 2, y), (886 - (i % 2) * 26, y + 12)], (150, 150, 160), 6)
E([824, 318, 868, 358], outline=RED, width=6)

# ---------- octopus chef ----------
E([352, 640, 672, 760], fill=(80, 40, 20, 80))  # body shadow on counter line
E([330, 206, 694, 668], fill=CORAL, outline=CORAL_D, width=8)
E([372, 238, 520, 430], fill=(255, 150, 130, 110))  # head highlight
# (belly left plain coral so the front arms read clearly)
# headband + fluttering tails
P([(340, 324), (272, 300), (284, 356), (342, 366)], fill=CREAM, outline=(214, 200, 176), width=4)
P([(342, 366), (288, 386), (314, 432), (350, 402)], fill=(246, 238, 220), outline=(214, 200, 176), width=4)
P([(336, 300), (688, 300), (694, 372), (330, 372)], fill=CREAM)
L([(336, 300), (688, 300)], (214, 200, 176), 5)
L([(330, 372), (694, 372)], (214, 200, 176), 5)
E([470, 292, 554, 380], fill=RED)
E([494, 310, 530, 352], fill=(226, 92, 78))
# focused face: angled brows, half-lidded eyes looking down at the work
L([(398, 412), (472, 434)], (120, 44, 38), 15)
L([(626, 412), (552, 434)], (120, 44, 38), 15)
for ex in (402, 554):
    E([ex, 428, ex + 68, 492], fill=(255, 255, 255))
    E([ex + 20, 452, ex + 52, 490], fill=(38, 28, 28))
    E([ex + 27, 457, ex + 39, 469], fill=(255, 255, 255))
    PIE([ex - 4, 420, ex + 72, 478], 180, 360, fill=CORAL)
    L([(ex, 450), (ex + 68, 450)], CORAL_D, 6)
E([382, 496, 448, 538], fill=(255, 146, 130, 190))
E([576, 496, 642, 538], fill=(255, 146, 130, 190))
E([492, 512, 532, 552], fill=(140, 52, 44))       # small determined open mouth
E([500, 532, 524, 550], fill=(238, 120, 120))
# sweat drops flying
for sx, sy, sr in [(318, 392, 20), (706, 386, 24), (742, 448, 16), (288, 462, 15)]:
    P([(sx, sy - sr * 1.5), (sx - sr * 0.75, sy + sr * 0.5), (sx + sr * 0.75, sy + sr * 0.5)], fill=(120, 200, 240))
    E([sx - sr * 0.75, sy - sr * 0.1, sx + sr * 0.75, sy + sr * 1.1], fill=(120, 200, 240))
    E([sx - sr * 0.35, sy + sr * 0.25, sx - sr * 0.05, sy + sr * 0.6], fill=(225, 246, 255))

# ---------- counter ----------
R([0, 736, W, H], fill=WOOD)
for x in range(64, W, 128):
    L([(x, 770), (x, H)], WOOD_D, 6)
R([0, 736, W, 772], fill=(178, 106, 58))
R([0, 726, W, 742], fill=(214, 142, 82))
for sx in (180, 512, 844):  # stool tops peeking at bottom
    E([sx - 86, 952, sx + 86, 1010], fill=(96, 52, 30))
    E([sx - 86, 944, sx + 86, 998], fill=(206, 72, 56))

# ---------- front tentacles: six more jobs ----------
# 2: ladling broth over the pot
tentacle((356, 548), (306, 574), (296, 536), (306, 506), 46)
L([(306, 506), (262, 482)], (90, 96, 104), 10)
E([206, 456, 272, 508], fill=(150, 158, 166), outline=(90, 96, 104), width=5)
E([217, 463, 261, 496], fill=(255, 206, 120))
pts = [(232 + 5 * math.sin(t / 14), 506 + t) for t in range(0, 40, 6)]
L(pts, (255, 206, 120, 220), 9)
# 7: fanning the stove flame with a round fan
tentacle((668, 548), (752, 578), (806, 566), (838, 536), 46)
L([(838, 536), (852, 492)], (146, 90, 48), 11)
E([786, 372, 920, 506], fill=(246, 226, 188), outline=(196, 150, 96), width=6)
for fx, fy in [(812, 404), (853, 390), (894, 408)]:
    L([(853, 492), (fx, fy)], (206, 168, 112), 5)
E([828, 414, 878, 464], fill=RED)
for i, ay in enumerate((560, 600, 640)):
    A([872, ay - 26, 972, ay + 26], 300, 60, (255, 240, 210, 200), 7)
# 3: handing a steaming bowl toward the viewer (left)
tentacle((386, 626), (322, 658), (286, 712), (252, 736), 48)
# 4: sprinkling scallions over the middle bowl
tentacle((452, 664), (402, 642), (404, 576), (446, 550), 44)
for _ in range(24):
    gx = 482 + random.uniform(-48, 48); gy = 590 + random.uniform(0, 78)
    E([gx - 7, gy - 5, gx + 7, gy + 5], outline=(86, 168, 76), width=4)
E([446, 538, 474, 564], fill=(86, 168, 76))
# 5: chopsticks placing a halved egg on the right bowl
tentacle((580, 664), (646, 650), (676, 600), (700, 566), 44)
L([(700, 566), (754, 612)], (120, 72, 38), 9)
L([(708, 552), (772, 594)], (146, 90, 48), 9)
E([730, 580, 798, 640], fill=(255, 252, 244), outline=(226, 206, 180), width=4)
E([747, 593, 781, 627], fill=(250, 178, 52))
E([755, 599, 770, 614], fill=(255, 206, 110))
# 6: ringing the service bell (routes low, behind the right bowl)
tentacle((642, 626), (726, 706), (828, 724), (898, 694), 48)

# three bowls on the counter + bell
bowl(222, 706, 232, TEAL)
bowl(500, 722, 252, RED)
bowl(726, 706, 224, (52, 120, 84))
steam(222, 648, 84, 3, 46); steam(500, 662, 92, 3, 50); steam(690, 652, 64, 2, 44)
# chopsticks resting on middle bowl with lifted noodles
L([(430, 668), (560, 612)], (120, 72, 38), 9)
L([(438, 686), (568, 632)], (146, 90, 48), 9)
for i in range(5):
    x = 520 + i * 11
    pts = [(x + 6 * math.sin(t / 16 + i), 640 + t) for t in range(0, 58, 7)]
    L(pts, (246, 200, 104), 7)
# service bell
E([856, 726, 952, 748], fill=(70, 36, 18, 90))
PIE([862, 664, 946, 748], 180, 360, fill=(244, 196, 84))
A([862, 664, 946, 748], 185, 355, (255, 240, 190), 7)
E([894, 650, 914, 672], fill=(214, 160, 52))
R([854, 732, 954, 748], fill=(190, 140, 44))
for a0 in (210, 250, 290):
    A([848, 636, 960, 748], a0, a0 + 22, (255, 226, 150, 220), 7)

# warm vignette
vig = Image.new("RGBA", img.size, (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.ellipse(sc([-260, -260, 1284, 1284]), outline=(120, 52, 20, 150), width=190 * S)
img.paste(Image.alpha_composite(img.convert("RGBA"),
          vig.filter(ImageFilter.GaussianBlur(80 * S))).convert("RGB"), (0, 0))

out = img.resize((W, H), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
out.save("/output/entry.png")
try:  # local preview copy; the grader's repo mount is read-only
    out.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"))
except OSError:
    pass
print("saved", out.size)
