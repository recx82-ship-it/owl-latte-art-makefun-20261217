#!/usr/bin/env python3
"""Sleepy owl barista pouring a crooked-heart latte. 1024x1024 PNG, PIL only."""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample, downscaled to 1024
W = H = 1024 * S
INK = (74, 44, 32)


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for p in (f"/usr/share/fonts/truetype/dejavu/{name}", name):
        try:
            return ImageFont.truetype(p, size * S)
        except Exception:
            pass
    return ImageFont.load_default()


def heart_points(cx, cy, scale, tilt=0.0, skew=1.0, yscale=1.0):
    pts = []
    for i in range(120):
        t = 2 * math.pi * i / 120
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        # skew: right lobe squashed -> hilariously crooked
        if x > 0:
            x *= skew
            y *= 0.72
        else:
            y *= 1.08
        xr = x * math.cos(tilt) - (-y) * math.sin(tilt)
        yr = x * math.sin(tilt) + (-y) * math.cos(tilt)
        pts.append(((cx + xr * scale) * S, (cy + yr * scale * yscale) * S))
    return pts


def main() -> None:
    img = Image.new("RGB", (W, H), (253, 232, 205))
    d = ImageDraw.Draw(img, "RGBA")

    def E(box, **kw):
        d.ellipse([v * S for v in box], **kw)

    def R(box, r=0, **kw):
        d.rounded_rectangle([v * S for v in box], radius=r * S, **kw)

    def P(pts, **kw):
        d.polygon([(x * S, y * S) for x, y in pts], **kw)

    def L(pts, fill=INK, w=6):
        d.line([(x * S, y * S) for x, y in pts], fill=fill, width=w * S, joint="curve")

    # warm wall gradient + floor/counter
    for y in range(1024):
        t = y / 1024
        d.line([(0, y * S), (W, y * S)],
               fill=(int(253 - 25 * t), int(232 - 45 * t), int(205 - 70 * t)))
    R([-20, 760, 1044, 1044], 0, fill=(146, 92, 58))
    R([-20, 740, 1044, 790], 10, fill=(176, 118, 74), outline=INK, width=5 * S)
    for x in range(60, 1024, 150):
        L([(x, 800), (x - 30, 1024)], fill=(120, 74, 45), w=4)

    # window with morning sun, right top
    R([700, 70, 960, 340], 24, fill=(255, 244, 200), outline=INK, width=7 * S)
    E([790, 105, 890, 205], fill=(255, 196, 64), outline=INK, width=5 * S)
    L([(830, 70), (830, 340)], w=5); L([(700, 205), (960, 205)], w=5)
    # bunting
    L([(0, 60), (512, 130), (1024, 50)], w=4)
    cols = [(232, 106, 90), (244, 183, 97), (122, 178, 140), (110, 165, 205)]
    for i, x in enumerate(range(40, 1000, 95)):
        y = 68 + 55 * math.sin(math.pi * x / 1024)
        P([(x, y), (x + 62, y + 4), (x + 30, y + 66)], fill=cols[i % 4], outline=INK)
    # hanging lamp
    L([(180, 0), (180, 120)], w=5)
    P([(120, 185), (240, 185), (205, 118), (155, 118)], fill=(232, 106, 90), outline=INK)
    E([162, 178, 198, 214], fill=(255, 220, 120), outline=INK, width=4 * S)
    # menu board
    R([70, 250, 300, 430], 14, fill=(70, 62, 58), outline=INK, width=6 * S)
    d.text((185 * S, 282 * S), "MENU", font=font(34), fill=(255, 240, 210), anchor="mm")
    for i, item in enumerate(["latte .... ?", "heart ...~", "zzz ......"]):
        d.text((92 * S, (330 + i * 38) * S), item, font=font(25, False),
               fill=(240, 230, 210), anchor="lm")

    # ---- tiny sleepy owl (left of mug, standing on counter) ----
    # feet
    for fx in (330, 430):
        E([fx - 42, 722, fx + 42, 756], fill=(244, 164, 60), outline=INK, width=5 * S)
    # body
    E([245, 330, 545, 745], fill=(168, 118, 82), outline=INK, width=8 * S)
    E([300, 520, 490, 725], fill=(250, 230, 198))  # belly
    # ruffled feather tufts on head (zigzags)
    for cx, flip in ((315, -1), (475, 1)):
        P([(cx, 385), (cx + flip * 42, 300), (cx + flip * 8, 360),
           (cx + flip * 52, 345), (cx + flip * 16, 405)], fill=(140, 94, 64), outline=INK)
    # stray ruffled feathers sticking out
    for x, y, a in [(252, 470, -40), (540, 430, 35), (262, 580, -30)]:
        L([(x, y), (x + a, y - 34), (x + a // 3, y - 8)], fill=(120, 78, 52), w=7)
    # face disc
    E([285, 355, 505, 560], fill=(253, 238, 212), outline=INK, width=5 * S)
    # left eye: half-shut (heavy lid), right eye: droopy with big pupil looking at mug
    E([318, 420, 388, 490], fill=(255, 255, 255), outline=INK, width=5 * S)
    E([338, 448, 368, 484], fill=(40, 28, 24))  # pupil peeking under lid
    P([(314, 414), (392, 414), (392, 452), (314, 466)], fill=(196, 148, 104), outline=INK)
    L([(318, 458), (388, 446)], w=7)  # sleepy lid line
    E([404, 418, 478, 496], fill=(255, 255, 255), outline=INK, width=5 * S)
    E([434, 444, 468, 486], fill=(40, 28, 24))
    E([444, 450, 456, 464], fill=(255, 255, 255))
    P([(400, 412), (482, 412), (482, 440), (400, 430)], fill=(196, 148, 104), outline=INK)
    # sleepy lashes / Zzz
    d.text((545 * S, 300 * S), "z", font=font(44), fill=(110, 130, 180), anchor="mm")
    d.text((585 * S, 258 * S), "Z", font=font(62), fill=(90, 115, 175), anchor="mm")
    # beak, slightly open with effort
    P([(378, 492), (418, 492), (398, 528)], fill=(244, 164, 60), outline=INK)
    E([386, 516, 410, 536], fill=(180, 90, 70), outline=INK, width=3 * S)
    # rosy cheeks
    E([300, 492, 352, 528], fill=(246, 160, 140, 170))
    E([448, 492, 500, 528], fill=(246, 160, 140, 170))
    # apron
    P([(320, 545), (472, 545), (500, 720), (292, 720)], fill=(250, 248, 240), outline=INK)
    R([292, 545, 500, 578], 8, fill=(122, 178, 140), outline=INK, width=4 * S)
    R([355, 625, 440, 700], 12, fill=(235, 242, 235), outline=INK, width=4 * S)
    d.text((397 * S, 662 * S), "OWL", font=font(30), fill=(90, 140, 105), anchor="mm")
    # left wing resting, right wing stretched out holding pitcher
    E([215, 520, 315, 680], fill=(140, 94, 64), outline=INK, width=6 * S)
    P([(480, 540), (625, 455), (660, 505), (515, 620)], fill=(140, 94, 64), outline=INK)
    for i in range(3):  # wing feather lines
        L([(505 + i * 8, 575 - i * 18), (620, 492 - i * 12)], fill=(110, 70, 45), w=4)

    # ---- milk pitcher, tilted, in wing ----
    P([(600, 400), (720, 435), (700, 560), (590, 525)], fill=(205, 215, 225), outline=INK)
    P([(600, 400), (655, 385), (720, 435), (665, 455)], fill=(235, 242, 248), outline=INK)  # spout rim
    E([628, 392, 700, 428], fill=(255, 252, 245), outline=INK, width=4 * S)  # milk surface
    d.arc([565 * S, 430 * S, 650 * S, 540 * S], 90, 275, fill=INK, width=9 * S)  # handle
    # pouring milk stream (wobbly, sleepy aim) + droplets
    stream = [(700, 445), (742, 520), (728, 600), (752, 672)]
    L(stream, fill=(255, 252, 245), w=17)
    L(stream, fill=(220, 205, 180), w=3)
    for x, y, r in [(712, 555, 9), (770, 600, 7), (720, 640, 6)]:
        E([x - r, y - r, x + r, y + r], fill=(255, 252, 245), outline=INK, width=3 * S)

    # ---- big ceramic mug ----
    P([(600, 665), (920, 665), (895, 905), (625, 905)], fill=(110, 165, 205), outline=INK)
    d.arc([855 * S, 700 * S, 1005 * S, 855 * S], -75, 85, fill=INK, width=26 * S)
    d.arc([855 * S, 700 * S, 1005 * S, 855 * S], -75, 85, fill=(110, 165, 205), width=16 * S)
    R([600, 860, 920, 905], 6, fill=(88, 140, 180))
    # coffee surface
    E([600, 625, 920, 715], fill=(122, 74, 45), outline=INK, width=7 * S)
    E([622, 636, 898, 704], fill=(150, 96, 58))
    # hilariously crooked heart: huge left lobe, squashed right, tilted, with a drip tail
    d.polygon(heart_points(745, 668, 4.6, tilt=0.30, skew=0.42, yscale=0.52), fill=(255, 248, 232))
    d.polygon(heart_points(745, 668, 3.3, tilt=0.30, skew=0.42, yscale=0.52), fill=(246, 226, 196))
    L([(800, 700), (845, 690), (872, 668)], fill=(255, 248, 232), w=10)  # drip escaping
    E([868, 656, 890, 678], fill=(255, 248, 232))
    # foam splashes on counter
    for x, y, r in [(575, 760, 14), (610, 782, 9), (935, 765, 11)]:
        E([x - r, y - r // 2, x + r, y + r // 2], fill=(255, 248, 232), outline=INK, width=3 * S)
    # steam curls
    for x in (680, 760, 840):
        pts = [(x + 14 * math.sin((y - 600) / 30), y) for y in range(600, 500, -10)]
        L(pts, fill=(255, 255, 255, 200), w=8)
    # caption
    R([300, 928, 724, 992], 30, fill=(255, 248, 232), outline=INK, width=5 * S)
    d.text((512 * S, 960 * S), "first try... nailed it?", font=font(38),
           fill=INK, anchor="mm")

    img = img.resize((1024, 1024), Image.LANCZOS)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {img.size} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
