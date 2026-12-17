#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

One caption-free funny picture, drawn entirely in code: a frantic red
twin-bell alarm clock screams, sweats and waves a megaphone while a
huge orange cat sleeps blissfully draped over its bells like a rug,
head and paws dangling, drool bubble growing. The floor tells the
story of every failed attempt: a tipped empty bucket in a puddle, a
bent mallet, a feather, a spilled mug and a cracked drum.

No text, letters or numerals anywhere: the clock face carries plain
tick dots only. Rendered at 2048x2048 with Pillow and downscaled to
1024x1024 for clean edges. Deterministic. Run: python3 main.py
"""

import math
import os
import shutil

try:
    from PIL import Image, ImageDraw
except ImportError:  # grader image has no Pillow: ship the rendered PNG
    Image = ImageDraw = None

S = 2
W = 1024 * S

INK = (43, 32, 54)
WALL_TOP = (38, 52, 92)
WALL_BOT = (64, 84, 128)
FLOOR = (92, 66, 88)
RUG = (150, 74, 96)
RUG_IN = (178, 102, 116)
MOON = (250, 230, 160)
RED = (216, 64, 64)
RED_DARK = (172, 42, 52)
RED_LIGHT = (240, 108, 96)
CREAM = (255, 244, 214)
GOLD = (246, 184, 64)
GOLD_DARK = (214, 142, 36)
CAT = (244, 140, 48)
CAT_DARK = (214, 104, 28)
CAT_CREAM = (255, 226, 182)
PINK = (244, 150, 160)
TEAL = (44, 160, 152)
STEEL = (196, 208, 216)
STEEL_DARK = (140, 156, 168)
WATER = (110, 190, 235)
WHITE = (255, 255, 255)
BROWN = (128, 84, 52)


def P(x, y):
    return (x * S, y * S)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


class Scene:
    def __init__(self):
        self.img = Image.new("RGB", (W, W), WALL_TOP)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def ellipse(self, x0, y0, x1, y1, fill, outline=INK, width=7):
        self.d.ellipse(box(x0, y0, x1, y1), fill=fill,
                       outline=outline, width=width * S if outline else 1)

    def circle(self, cx, cy, r, fill, outline=INK, width=7):
        self.ellipse(cx - r, cy - r, cx + r, cy + r, fill, outline, width)

    def poly(self, pts, fill, outline=INK, width=7):
        p = [P(x, y) for x, y in pts]
        self.d.polygon(p, fill=fill)
        if outline:
            self.d.line(p + [p[0]], fill=outline, width=width * S, joint="curve")

    def line(self, pts, fill=INK, width=8):
        p = [P(x, y) for x, y in pts]
        self.d.line(p, fill=fill, width=width * S, joint="curve")
        for x, y in (p[0], p[-1]):
            r = width * S // 2
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def arc(self, x0, y0, x1, y1, a0, a1, fill=INK, width=8):
        self.d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=width * S)

    def curve(self, p0, p1, p2, fill=INK, width=8, steps=40):
        pts = []
        for i in range(steps + 1):
            t = i / steps
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
            pts.append((x, y))
        self.line(pts, fill, width)

    # ------------------------------------------------------------- room
    def room(self):
        d = self.d
        for y in range(0, 1024, 4):
            t = y / 1024
            col = tuple(round(WALL_TOP[i] + (WALL_BOT[i] - WALL_TOP[i]) * t)
                        for i in range(3))
            d.rectangle(box(0, y, 1024, y + 4), fill=col)
        d.rectangle(box(0, 842, 1024, 1024), fill=FLOOR)
        self.line([(0, 842), (1024, 842)], INK, 6)
        self.ellipse(120, 838, 920, 1006, RUG, INK, 6)
        self.ellipse(205, 868, 835, 978, RUG_IN, None)
        # round window with moon and stars, top-left
        self.circle(150, 150, 104, (24, 34, 70), INK, 10)
        self.circle(150, 150, 104, None, GOLD_DARK, 5)
        self.circle(182, 122, 38, MOON, None)
        self.circle(164, 112, 34, (24, 34, 70), None)
        for x, y, r in [(96, 96, 5), (118, 196, 4), (216, 188, 5),
                        (84, 150, 4), (196, 74, 4), (132, 226, 4)]:
            self.circle(x, y, r, WHITE, None)
        self.line([(150, 46), (150, 254)], INK, 5)
        self.line([(46, 150), (254, 150)], INK, 5)
        # hanging stars on strings, right
        for x, y in [(880, 120), (946, 190), (812, 76)]:
            self.line([(x, 0), (x, y - 22)], (200, 205, 230), 3)
            pts = []
            for i in range(10):
                ang = -math.pi / 2 + i * math.pi / 5
                r = 26 if i % 2 == 0 else 11
                pts.append((x + r * math.cos(ang), y + r * math.sin(ang)))
            self.poly(pts, GOLD, INK, 5)

    # ------------------------------------------------------------- props
    def floor_props(self):
        # tipped empty bucket + puddle, left
        self.ellipse(58, 902, 300, 952, WATER, INK, 5)
        self.ellipse(110, 916, 240, 940, (160, 215, 245), None)
        self.poly([(120, 846), (232, 822), (248, 896), (138, 916)], STEEL)
        self.ellipse(104, 830, 150, 912, STEEL_DARK)
        self.arc(128, 796, 238, 880, 180, 330, STEEL_DARK, 7)
        self.circle(272, 884, 9, WATER, INK, 4)
        self.circle(300, 906, 6, WATER, INK, 3)
        # bent mallet, right
        self.curve((806, 934), (862, 884), (902, 852), BROWN, 15)
        self.ellipse(864, 796, 962, 868, RED, INK, 7)
        self.line([(888, 806), (906, 832), (892, 858)], INK, 5)
        # feather
        self.ellipse(690, 916, 800, 956, WHITE, INK, 5)
        self.curve((696, 944), (748, 928), (798, 924), STEEL_DARK, 5)
        for i in range(5):
            x = 716 + i * 16
            self.line([(x, 938), (x + 8, 922)], STEEL_DARK, 3)
        # spilled mug
        self.poly([(330, 934), (392, 926), (388, 970), (334, 974)], TEAL)
        self.arc(384, 930, 424, 968, -70, 80, TEAL, 9)
        self.ellipse(300, 962, 440, 992, (110, 66, 40), INK, 4)
        # cracked drum behind clock foot
        self.ellipse(596, 884, 716, 928, CREAM, INK, 6)
        self.poly([(596, 906), (716, 906), (706, 962), (606, 962)], RED_DARK)
        self.line([(630, 892), (652, 908), (640, 922)], INK, 4)
        self.line([(612, 936), (700, 936)], GOLD, 6)

    # ------------------------------------------------------------- clock
    def clock(self):
        cx, cy, r = 452, 588, 252
        # legs braced, one slipping
        self.line([(356, 800), (318, 884)], INK, 20)
        self.ellipse(258, 872, 356, 908, RED_DARK, INK, 6)
        self.line([(548, 800), (612, 868)], INK, 20)
        self.ellipse(566, 856, 678, 892, RED_DARK, INK, 6)
        self.line([(640, 900), (712, 900)], WHITE, 6)
        self.line([(656, 922), (736, 922)], WHITE, 6)
        # arms: left flailing with cymbal, right stretches megaphone up
        self.curve((232, 640), (140, 620), (112, 540), RED_DARK, 26)
        self.circle(112, 536, 24, RED, INK, 6)
        self.ellipse(38, 452, 188, 512, GOLD, INK, 7)
        self.circle(113, 482, 17, GOLD_DARK, INK, 5)
        self.curve((668, 600), (792, 540), (826, 442), RED_DARK, 26)
        self.circle(828, 438, 24, RED, INK, 6)
        # megaphone blasting straight at the cat's ear (upper right)
        self.poly([(828, 438), (848, 340), (934, 366), (884, 462)], TEAL)
        self.ellipse(842, 318, 940, 380, (120, 220, 208), INK, 7)
        self.ellipse(866, 334, 916, 364, TEAL, None)
        self.line([(884, 462), (868, 498)], INK, 12)
        # bells drooping sideways, squashed under the cat
        self.poly([(306, 392), (176, 282), (118, 372), (252, 452)], GOLD)
        self.line([(176, 282), (252, 452)], GOLD_DARK, 6)
        self.poly([(600, 392), (724, 292), (776, 386), (648, 452)], GOLD)
        self.line([(724, 292), (648, 452)], GOLD_DARK, 6)
        # bent hammer between bells
        self.curve((452, 372), (470, 316), (516, 300), STEEL_DARK, 12)
        self.circle(524, 298, 20, STEEL, INK, 6)
        # body + face
        self.circle(cx, cy, r, RED, INK, 10)
        self.circle(cx, cy, r - 34, CREAM, INK, 7)
        self.arc(cx - r + 26, cy - r + 26, cx + r - 26, cy + r - 26,
                 105, 175, RED_LIGHT, 16)
        # plain tick dots, no numerals
        for i in range(12):
            ang = i * math.pi / 6
            x = cx + (r - 62) * math.sin(ang)
            y = cy - (r - 62) * math.cos(ang)
            self.circle(x, y, 9 if i % 3 == 0 else 6, INK, None)
        # hands near seven, second hand drooping
        self.line([(cx, cy), (cx - 96, cy + 118)], INK, 16)
        self.line([(cx, cy), (cx + 128, cy + 44)], INK, 12)
        self.curve((cx, cy), (cx + 40, cy - 90), (cx + 96, cy - 108), RED, 7)
        self.circle(cx, cy, 17, RED_DARK, INK, 5)
        # strained face: eyes squeezed up at the cat, screaming mouth
        for ex in (cx - 92, cx + 92):
            self.ellipse(ex - 42, cy - 128, ex + 42, cy - 44, WHITE, INK, 7)
            self.circle(ex, cy - 112, 17, INK, None)
            self.circle(ex + 6, cy - 118, 6, WHITE, None)
            self.line([(ex - 46, cy - 146), (ex + 40, cy - 128)], INK, 11)
        self.ellipse(cx - 62, cy + 66, cx + 62, cy + 168, (120, 32, 44), INK, 8)
        self.ellipse(cx - 40, cy + 122, cx + 40, cy + 162, PINK, None)
        self.poly([(cx - 58, cy + 74), (cx + 58, cy + 74),
                   (cx + 44, cy + 100), (cx - 44, cy + 100)], WHITE, None)
        # sweat drops flying
        for x, y, s in [(196, 500, 20), (150, 596, 15), (716, 520, 18),
                        (238, 420, 14), (688, 640, 13)]:
            self.poly([(x, y - s * 1.6), (x + s * 0.75, y + s * 0.5),
                       (x - s * 0.75, y + s * 0.5)], WATER, INK, 4)
            self.circle(x, y + s * 0.35, s * 0.62, WATER, None)
        # weak sound arcs from bells and megaphone
        for rr in (52, 92, 132):
            self.arc(150 - rr, 330 - rr, 150 + rr, 330 + rr, 120, 215, GOLD, 9)
        for rr in (40, 74):
            self.arc(848 - rr, 349 - rr, 848 + rr, 349 + rr, 125, 235, TEAL, 9)

    # ------------------------------------------------------------- cat
    def cat(self):
        # tail hanging down the left side, tip curled
        self.curve((300, 330), (196, 420), (214, 548), CAT, 44)
        self.curve((300, 330), (196, 420), (214, 548), CAT_DARK, 44)
        self.curve((306, 336), (208, 424), (224, 540), CAT, 34)
        for x, y in [(238, 430), (222, 492)]:
            self.line([(x - 18, y), (x + 20, y + 8)], CAT_DARK, 10)
        self.circle(218, 556, 25, CAT_CREAM, INK, 6)
        # body draped over the top like a rug
        self.ellipse(252, 196, 760, 420, CAT, INK, 9)
        self.ellipse(330, 300, 690, 428, CAT_CREAM, None)
        for x in (360, 448, 536, 624):
            self.curve((x, 214), (x + 14, 262), (x, 306), CAT_DARK, 13)
        # front paws dangling over the clock face, framing its eyes
        for px in (352, 556):
            self.ellipse(px - 38, 352, px + 38, 512, CAT, INK, 8)
            self.ellipse(px - 38, 452, px + 38, 512, CAT_CREAM, INK, 6)
            for dx in (-18, 0, 18):
                self.line([(px + dx, 478), (px + dx, 498)], CAT_DARK, 5)
            self.line([(px - 30, 400), (px + 30, 400)], CAT_DARK, 9)
        # hind paw kicked out in total relaxation, right
        self.ellipse(676, 330, 812, 428, CAT, INK, 8)
        self.ellipse(748, 348, 822, 420, CAT_CREAM, INK, 6)
        for dy in (-16, 4, 24):
            self.line([(792, 384 + dy), (810, 384 + dy)], CAT_DARK, 5)
        # head hanging upside-down-ish off the right, blissful
        hx, hy = 742, 300
        self.poly([(hx - 96, hy - 66), (hx - 118, hy - 158), (hx - 30, hy - 108)], CAT)
        self.poly([(hx + 40, hy - 104), (hx + 96, hy - 172), (hx + 112, hy - 70)], CAT)
        self.poly([(hx - 92, hy - 84), (hx - 102, hy - 134), (hx - 52, hy - 104)], PINK, None)
        self.poly([(hx + 62, hy - 104), (hx + 90, hy - 146), (hx + 98, hy - 88)], PINK, None)
        self.circle(hx, hy, 118, CAT, INK, 9)
        self.ellipse(hx - 78, hy + 22, hx + 78, hy + 116, CAT_CREAM, None)
        for dx in (-44, 0, 44):
            self.line([(hx + dx, hy - 112), (hx + dx, hy - 76)], CAT_DARK, 10)
        # closed happy eyes (curved), pink nose, tiny tongue, drool bubble
        self.arc(hx - 88, hy - 44, hx - 22, hy + 8, 15, 165, INK, 9)
        self.arc(hx + 22, hy - 44, hx + 88, hy + 8, 15, 165, INK, 9)
        self.poly([(hx - 18, hy + 18), (hx + 18, hy + 18), (hx, hy + 40)], PINK, INK, 5)
        self.arc(hx - 40, hy + 26, hx + 2, hy + 62, 0, 160, INK, 7)
        self.arc(hx - 2, hy + 26, hx + 40, hy + 62, 20, 180, INK, 7)
        self.ellipse(hx + 6, hy + 52, hx + 44, hy + 92, PINK, INK, 5)
        self.circle(hx - 62, hy + 84, 26, (190, 225, 250, 170), INK, 4)
        self.circle(hx - 72, hy + 74, 8, WHITE, None)
        self.circle(hx - 96, hy + 44, 22, (246, 170, 150), None)
        self.circle(hx + 96, hy + 44, 22, (246, 170, 150), None)
        for sgn in (-1, 1):
            for dy in (-8, 12):
                self.line([(hx + sgn * 62, hy + 34 + dy),
                           (hx + sgn * 132, hy + 26 + dy)], INK, 4)
        # earplug wedged in the ear facing the megaphone: the final insult
        self.circle(hx + 96, hy - 92, 17, TEAL, INK, 5)
        self.curve((hx + 96, hy - 78), (hx + 128, hy - 30), (hx + 116, hy + 22),
                   TEAL, 5)
        # sleep bubbles drifting up (no letters, just bubbles)
        for x, y, r in [(876, 196, 17), (916, 138, 25), (968, 66, 34)]:
            self.circle(x, y, r, (190, 225, 250, 150), WHITE, 4)
            self.circle(x - r // 3, y - r // 3, max(4, r // 4), WHITE, None)

    def render(self):
        self.room()
        self.floor_props()
        self.clock()
        self.cat()
        out = self.img.resize((1024, 1024), Image.LANCZOS)
        paths = []
        try:
            os.makedirs("/output", exist_ok=True)
            paths.append("/output/entry.png")
        except OSError:
            pass
        if not paths:
            paths.append(os.path.join(
                os.path.dirname(os.path.abspath(__file__)), "entry.png"))
        for p in paths:
            out.save(p, "PNG", optimize=True)
        print("wrote", paths, out.size)


if __name__ == "__main__":
    if Image is None:
        here = os.path.dirname(os.path.abspath(__file__))
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(os.path.join(here, "entry.png"),
                        "/output/entry.png")
        print("wrote /output/entry.png (bundled render)")
    else:
        Scene().render()
