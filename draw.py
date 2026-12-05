"""Build step for the 5 December 2026 front page (entry.png).

Draws the newspaper page with PIL in this environment. The entry
program itself (main.py) is a separate stdlib-only copier; this
file is only the build step that produces the image.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / "entry.png"

PAGE = 1024
PAPER = (246, 239, 221)
INK = (26, 26, 26)
SOFT = (90, 82, 68)

FONTS = Path("/usr/share/fonts/truetype/dejavu")
SERIF = str(FONTS / "DejaVuSerif-Bold.ttf")
SANS = str(FONTS / "DejaVuSans.ttf")
SANS_B = str(FONTS / "DejaVuSans-Bold.ttf")


def face(path, size):
    return ImageFont.truetype(path, size)


def split_lines(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        cand = (cur + " " + word).strip()
        if d.textlength(cand, font=fnt) <= width:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def best_size(d, text, path, top, width):
    size = top
    while size > 10:
        fnt = face(path, size)
        if d.textlength(text, font=fnt) <= width:
            return fnt
        size -= 1
    return face(path, 10)


def bar(d, box, text, colour, size=34):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=colour)
    fnt = best_size(d, text, SANS_B, size, x1 - x0 - 24)
    d.text((x0 + 14, y0 + (y1 - y0 - fnt.size) // 2 - 2),
           text, font=fnt, fill=(255, 255, 255))


def blurb(d, box, text, size=25):
    x0, y0, x1, y1 = box
    fnt = face(SANS, size)
    step = size + 6
    for i, ln in enumerate(split_lines(d, text, fnt, x1 - x0)):
        d.text((x0, y0 + i * step), ln, font=fnt, fill=INK)


def story(d, box, head, colour, art, text, cap=25, bar_h=52,
          head_size=34, cap_lines=2):
    x0, y0, x1, y1 = box
    d.rectangle(box, outline=INK, width=3)
    bar(d, (x0, y0, x1, y0 + bar_h), head, colour, size=head_size)
    cap_h = cap_lines * (cap + 6) + 6
    art(d, (x0 + 3, y0 + bar_h, x1 - 3, y1 - cap_h), text)
    blurb(d, (x0 + 12, y1 - cap_h + 6, x1 - 12, y1 - 6),
          text, size=cap)


def masthead(d):
    d.text((PAGE // 2, 24), "5 DECEMBER 2026",
           font=face(SERIF, 88), fill=INK, anchor="ma")
    d.text((PAGE // 2, 128), "SATURDAY  \u00b7  THE WORLD IN ONE PAGE",
           font=face(SANS, 26), fill=SOFT, anchor="ma")
    d.line([(24, 168), (PAGE - 24, 168)], fill=INK, width=3)
    d.line([(24, 174), (PAGE - 24, 174)], fill=INK, width=1)


def art_papua(d, box, _text):
    """Burning street: smoke sky, dark buildings, barricade flames."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    for i, c in enumerate([(88, 86, 82), (112, 108, 102),
                           (142, 134, 126)]):
        d.rectangle([x0, y0 + i * h // 3, x1, y0 + (i + 1) * h // 3],
                    fill=c)
    # Building silhouettes with lit windows.
    for bx, bw, bh in [(0.02, 0.20, 0.42), (0.26, 0.16, 0.34),
                       (0.62, 0.18, 0.46), (0.84, 0.14, 0.36)]:
        d.rectangle([x0 + w * bx, y1 - h * bh, x0 + w * (bx + bw),
                     y1 - h * 0.18], fill=(52, 50, 48))
        for wy in (0.22, 0.34):
            d.rectangle([x0 + w * (bx + 0.04), y1 - h * (bh - wy + 0.10),
                         x0 + w * (bx + 0.09), y1 - h * (bh - wy + 0.02)],
                        fill=(250, 210, 110))
    # Road.
    d.rectangle([x0, y0 + h * 0.82, x1, y1], fill=(40, 40, 40))
    for dx in range(0, 8):
        d.rectangle([x0 + w * (0.04 + dx * 0.12), y0 + h * 0.90,
                     x0 + w * (0.09 + dx * 0.12), y0 + h * 0.93],
                    fill=(220, 220, 210))
    # Barricade flames, centre.
    fx, fy = x0 + w * 0.48, y0 + h * 0.78
    for r, c in [(46, (214, 48, 24)), (32, (240, 120, 30)),
                 (19, (250, 200, 60))]:
        pts = []
        for k in range(10):
            ang = k * math.pi / 5
            rr = r if k % 2 == 0 else r * 0.45
            pts.append((fx + rr * math.cos(ang),
                        fy - 10 + rr * math.sin(ang)))
        d.polygon(pts, fill=c)
    # Smoke puffs rising.
    for sx, sy, sr in [(0.40, 0.28, 15), (0.48, 0.18, 19),
                       (0.56, 0.26, 13)]:
        d.ellipse([x0 + w * sx - sr, y0 + h * sy - sr,
                   x0 + w * sx + sr, y0 + h * sy + sr],
                  fill=(70, 68, 66))


def art_bolton(d, box, _text):
    """Courthouse: pale sky, stone facade, columns, dark door."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(200, 208, 216))
    d.rectangle([x0, y0 + h * 0.78, x1, y1], fill=(150, 150, 146))
    # Main block and pediment.
    d.rectangle([x0 + w * 0.10, y0 + h * 0.34, x0 + w * 0.90,
                 y0 + h * 0.78], fill=(232, 228, 220))
    d.polygon([(x0 + w * 0.08, y0 + h * 0.34),
               (x0 + w * 0.50, y0 + h * 0.12),
               (x0 + w * 0.92, y0 + h * 0.34)], fill=(186, 182, 174))
    d.ellipse([x0 + w * 0.47, y0 + h * 0.22, x0 + w * 0.53,
               y0 + h * 0.22 + w * 0.06], fill=(90, 90, 96))
    # Four columns.
    for cx in (0.16, 0.36, 0.56, 0.76):
        d.rectangle([x0 + w * cx, y0 + h * 0.36, x0 + w * (cx + 0.06),
                     y0 + h * 0.76], fill=(245, 245, 240))
        d.rectangle([x0 + w * (cx - 0.01), y0 + h * 0.74,
                     x0 + w * (cx + 0.07), y0 + h * 0.78],
                    fill=(200, 196, 188))
    # Dark door between the middle columns.
    d.rectangle([x0 + w * 0.44, y0 + h * 0.56, x0 + w * 0.52,
                 y0 + h * 0.78], fill=(40, 40, 44))
    # Steps.
    for i in range(3):
        d.rectangle([x0 + w * (0.06 + i * 0.03), y0 + h * (0.80 + i * 0.05),
                     x0 + w * (0.94 - i * 0.03), y0 + h * (0.83 + i * 0.05)],
                    fill=(170, 168, 162))


def art_reko(d, box, _text):
    """Desert mine: sun, ochre hills, headframe tower, fence."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(250, 232, 190))
    d.ellipse([x0 + w * 0.80, y0 + h * 0.05, x0 + w * 0.94,
               y0 + h * 0.05 + w * 0.14], fill=(250, 220, 120))
    d.polygon([(x0, y0 + h * 0.62), (x0 + w * 0.35, y0 + h * 0.48),
               (x0 + w * 0.70, y0 + h * 0.62)], fill=(214, 178, 120))
    d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(196, 158, 104))
    # Headframe: A-frame legs with cross braces.
    tx = x0 + w * 0.30
    d.line([(tx, y0 + h * 0.14), (tx - w * 0.10, y1 - 6)],
           fill=(90, 70, 50), width=5)
    d.line([(tx, y0 + h * 0.14), (tx + w * 0.10, y1 - 6)],
           fill=(90, 70, 50), width=5)
    d.line([(tx - w * 0.05, y0 + h * 0.42), (tx + w * 0.05, y0 + h * 0.55)],
           fill=(90, 70, 50), width=3)
    d.line([(tx + w * 0.05, y0 + h * 0.42), (tx - w * 0.05, y0 + h * 0.55)],
           fill=(90, 70, 50), width=3)
    d.ellipse([tx - 9, y0 + h * 0.10, tx + 9, y0 + h * 0.10 + 18],
              fill=(60, 48, 36))
    # Small site building and fence.
    d.rectangle([x0 + w * 0.62, y0 + h * 0.66, x0 + w * 0.86,
                 y1 - 6], fill=(150, 120, 90))
    d.rectangle([x0 + w * 0.66, y0 + h * 0.70, x0 + w * 0.70,
                 y0 + h * 0.76], fill=(60, 52, 44))
    d.line([(x0, y0 + h * 0.86), (x1, y0 + h * 0.86)],
           fill=(90, 80, 66), width=2)
    for px in (0.06, 0.22, 0.48, 0.72, 0.94):
        d.line([(x0 + w * px, y0 + h * 0.82),
                (x0 + w * px, y0 + h * 0.92)], fill=(90, 80, 66),
               width=2)


def art_fujian(d, box, _text):
    """Tunnel mouth in a hillside: glow inside, road, truck, smoke."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(110, 140, 90))
    # Hillside slope.
    d.polygon([(x0, y0 + h * 0.60), (x0 + w * 0.28, y0 + h * 0.34),
               (x0 + w * 0.66, y0 + h * 0.60)], fill=(92, 122, 78))
    # Road band along the bottom.
    d.rectangle([x0, y0 + h * 0.74, x1, y1], fill=(118, 118, 116))
    for dx in range(0, 6):
        d.rectangle([x0 + w * (0.05 + dx * 0.16), y0 + h * 0.86,
                     x0 + w * (0.10 + dx * 0.16), y0 + h * 0.89],
                    fill=(240, 240, 235))
    # Tunnel mouth: dark arch with straight sides and a rounded top.
    ax0, ax1 = x0 + w * 0.38, x0 + w * 0.62
    ay0, ay1 = y0 + h * 0.16, y0 + h * 0.76
    d.rectangle([ax0, ay0 + (ay1 - ay0) * 0.5, ax1, ay1],
                fill=(28, 28, 32))
    d.pieslice([ax0, ay0, ax1, ay0 + (ay1 - ay0)], 180, 360,
               fill=(28, 28, 32))
    # Fire glow at the foot of the arch.
    d.ellipse([x0 + w * 0.43, y0 + h * 0.58, x0 + w * 0.57,
               y0 + h * 0.72], fill=(240, 140, 50))
    d.ellipse([x0 + w * 0.46, y0 + h * 0.62, x0 + w * 0.54,
               y0 + h * 0.70], fill=(250, 200, 60))
    # Truck on the road, left of the mouth.
    d.rectangle([x0 + w * 0.06, y0 + h * 0.62, x0 + w * 0.20,
                 y0 + h * 0.74], fill=(150, 60, 40))
    d.rectangle([x0 + w * 0.20, y0 + h * 0.66, x0 + w * 0.26,
                 y0 + h * 0.74], fill=(90, 90, 96))
    # Smoke above the mouth.
    for sx, sy, sr in [(0.46, 0.10, 8), (0.52, 0.05, 10),
                       (0.58, 0.10, 7)]:
        d.ellipse([x0 + w * sx - sr, y0 + h * sy - sr,
                   x0 + w * sx + sr, y0 + h * sy + sr],
                  fill=(96, 96, 94))


def art_abudhabi(d, box, _text):
    """Three flags over a round table: US, Russia, Ukraine."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(226, 230, 234))
    # Round table at the bottom.
    d.ellipse([x0 + w * 0.22, y0 + h * 0.72, x0 + w * 0.78,
               y0 + h * 0.86], fill=(150, 110, 70))
    d.rectangle([x0 + w * 0.46, y0 + h * 0.84, x0 + w * 0.54,
                 y1], fill=(120, 88, 56))
    # Flag poles.
    for px in (0.18, 0.50, 0.82):
        d.line([(x0 + w * px, y0 + h * 0.10), (x0 + w * px, y0 + h * 0.72)],
               fill=(60, 60, 60), width=3)
    # US flag: red and white stripes with a blue corner.
    ux, uy = x0 + w * 0.18, y0 + h * 0.10
    for i, c in enumerate([(178, 34, 52), (255, 255, 255),
                           (178, 34, 52), (255, 255, 255)]):
        d.rectangle([ux, uy + i * 7, ux + w * 0.20, uy + (i + 1) * 7],
                    fill=c)
    d.rectangle([ux, uy, ux + w * 0.08, uy + 14], fill=(40, 60, 120))
    # Russian flag: white, blue, red bands.
    rx, ry = x0 + w * 0.50, y0 + h * 0.10
    for i, c in enumerate([(255, 255, 255), (0, 90, 180),
                           (200, 30, 40)]):
        d.rectangle([rx, ry + i * 9, rx + w * 0.20, ry + (i + 1) * 9],
                    fill=c)
    # Ukrainian flag: blue over yellow.
    kx, ky = x0 + w * 0.82, y0 + h * 0.10
    for i, c in enumerate([(0, 110, 200), (250, 210, 0)]):
        d.rectangle([kx, ky + i * 14, kx + w * 0.20, ky + (i + 1) * 14],
                    fill=c)


def footer(d):
    d.line([(24, 962), (PAGE - 24, 962)], fill=INK, width=1)
    d.text((PAGE // 2, 972), "FIVE STORIES  \u00b7  ONE DAY  \u00b7  5 DECEMBER 2026",
           font=face(SANS, 22), fill=SOFT, anchor="ma")


def build():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    story(d, (24, 186, 1000, 516),
          "PAPUA RIOTS KILL 64", (122, 31, 31), art_papua,
          "At least 64 killed in three days of riots tied to "
          "Papua's independence anniversary; 39 dead in Wamena, "
          "11,000 displaced.", cap_lines=3)
    grid = [
        ((24, 528, 494, 734), "BOLTON JAILED SIX MONTHS",
         (43, 63, 90), art_bolton,
         "Ex-Trump adviser jailed six months over diary notes; "
         "$2.25M fine, pension lost."),
        ((506, 528, 1000, 734), "REKO DIQ HOSTAGES SEIZED",
         (31, 92, 61), art_reko,
         "Gunmen seize foreigners at Barrick's Reko Diq mine; "
         "rescue under way."),
        ((24, 746, 494, 952), "FUJIAN TUNNEL FIRE KILLS 26",
         (120, 50, 20), art_fujian,
         "Truck fire in the Jikeng tunnel late Friday kills 26; "
         "smoke traps cars."),
        ((506, 746, 1000, 952), "ABU DHABI TALKS END, NO DEAL",
         (20, 85, 90), art_abudhabi,
         "Ukraine talks end with no breakthrough; envoys head "
         "to Moscow, Dublin."),
    ]
    for box, head, colour, art, text in grid:
        story(d, box, head, colour, art, text, cap=20, bar_h=44,
              head_size=26)
    footer(d)
    img.save(OUT, format="PNG")
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
