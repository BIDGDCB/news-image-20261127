#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news summary image (1024x1024 PNG).

Six stories reported on Friday 27 November 2026, drawn from Reuters / BBC /
AP reporting and the day's digests. Flat vector-style icons, drawn with PIL
primitives only; no photos, no external assets.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (11, 31, 58)
PAPER = (244, 241, 234)
INK = (22, 28, 38)
MUTED = (90, 98, 112)
WHITE = (255, 255, 255)
GOLD = (212, 160, 60)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_drone(d, cx, cy, s, col):
    # quadcopter: central body, four arms, rotor discs
    arm = s * 0.52
    d.line([cx - arm, cy - arm, cx + arm, cy + arm], fill=col, width=max(4, s // 12))
    d.line([cx + arm, cy - arm, cx - arm, cy + arm], fill=col, width=max(4, s // 12))
    for dx, dy in ((-arm, -arm), (arm, -arm), (-arm, arm), (arm, arm)):
        d.ellipse([cx + dx - s * 0.22, cy + dy - s * 0.07,
                   cx + dx + s * 0.22, cy + dy + s * 0.07], fill=col)
    d.rounded_rectangle([cx - s * 0.30, cy - s * 0.20, cx + s * 0.30, cy + s * 0.20],
                        radius=s * 0.12, fill=col)
    d.ellipse([cx - s * 0.10, cy - s * 0.08, cx + s * 0.10, cy + s * 0.08],
              fill=WHITE)


def draw_chart(d, cx, cy, s, col):
    # three descending bars with a falling arrow
    bw, gap = s * 0.22, s * 0.10
    heights = (0.62, 0.42, 0.24)
    x0 = cx - s * 0.5
    for i, h in enumerate(heights):
        x = x0 + i * (bw + gap)
        top = cy + s * 0.35 - s * h
        d.rectangle([x, top, x + bw, cy + s * 0.35], fill=col)
    d.line([cx - s * 0.55, cy - s * 0.45, cx + s * 0.55, cy + s * 0.05],
           fill=(178, 44, 44), width=max(5, s // 11))
    d.polygon([(cx + s * 0.55, cy + s * 0.05), (cx + s * 0.32, cy + s * 0.02),
               (cx + s * 0.50, cy + s * 0.28)], fill=(178, 44, 44))


def draw_dove(d, cx, cy, s, col):
    # white flag on a pole: a truce / diplomacy emblem
    d.line([cx - s * 0.30, cy - s * 0.55, cx - s * 0.30, cy + s * 0.55],
           fill=col, width=max(5, s // 11))
    d.ellipse([cx - s * 0.36, cy - s * 0.62, cx - s * 0.24, cy - s * 0.50],
              fill=GOLD)
    d.polygon([(cx - s * 0.30, cy - s * 0.55), (cx + s * 0.55, cy - s * 0.42),
               (cx + s * 0.38, cy - s * 0.18), (cx + s * 0.55, cy + s * 0.02),
               (cx - s * 0.30, cy + s * 0.10)], fill=WHITE, outline=col)
    d.line([cx - s * 0.30, cy + s * 0.55, cx + s * 0.30, cy + s * 0.55],
           fill=col, width=max(5, s // 11))


def draw_bank(d, cx, cy, s, col):
    # classical bank: pediment, columns, steps
    d.polygon([(cx - s * 0.55, cy - s * 0.10), (cx, cy - s * 0.55),
               (cx + s * 0.55, cy - s * 0.10)], fill=col)
    for i in range(4):
        x = cx - s * 0.42 + i * s * 0.28
        d.rectangle([x, cy - s * 0.02, x + s * 0.10, cy + s * 0.42], fill=col)
    d.rectangle([cx - s * 0.55, cy + s * 0.42, cx + s * 0.55, cy + s * 0.52],
                fill=col)
    d.rectangle([cx - s * 0.62, cy + s * 0.55, cx + s * 0.62, cy + s * 0.62],
                fill=col)


def draw_virus(d, cx, cy, s, col):
    # microbe: spiked circle
    import math
    for k in range(10):
        a = math.radians(k * 36)
        x1, y1 = cx + math.cos(a) * s * 0.34, cy + math.sin(a) * s * 0.34
        x2, y2 = cx + math.cos(a) * s * 0.55, cy + math.sin(a) * s * 0.55
        d.line([x1, y1, x2, y2], fill=col, width=max(4, s // 13))
        d.ellipse([x2 - s * 0.07, y2 - s * 0.07, x2 + s * 0.07, y2 + s * 0.07],
                  fill=col)
    d.ellipse([cx - s * 0.34, cy - s * 0.34, cx + s * 0.34, cy + s * 0.34],
              fill=col)
    d.ellipse([cx - s * 0.16, cy - s * 0.20, cx - s * 0.02, cy - s * 0.06],
              fill=WHITE)
    d.ellipse([cx + s * 0.05, cy + s * 0.08, cx + s * 0.17, cy + s * 0.20],
              fill=WHITE)


def draw_people(d, cx, cy, s, col):
    # three figures walking with a downward arrow (falling numbers)
    for i, dx in enumerate((-s * 0.38, 0, s * 0.38)):
        px = cx + dx
        d.ellipse([px - s * 0.11, cy - s * 0.42, px + s * 0.11, cy - s * 0.20],
                  fill=col)
        d.rounded_rectangle([px - s * 0.13, cy - s * 0.16, px + s * 0.13,
                             cy + s * 0.30], radius=s * 0.08, fill=col)
    d.line([cx + s * 0.55, cy - s * 0.55, cx + s * 0.55, cy + s * 0.30],
           fill=(178, 44, 44), width=max(5, s // 11))
    d.polygon([(cx + s * 0.55, cy + s * 0.42), (cx + s * 0.36, cy + s * 0.16),
               (cx + s * 0.74, cy + s * 0.16)], fill=(178, 44, 44))


STORIES = [
    ("GULF ON EDGE", (178, 44, 44), draw_drone,
     "Kuwait drone strike kills two",
     "Two Italian technicians dead; tankers hit mines off Hormuz."),
    ("TRADE WAR", (176, 110, 20), draw_chart,
     "US partners reject new tariffs",
     "14 economies push back on Washington's new duties, covering half of world trade."),
    ("UKRAINE WAR", (38, 90, 140), draw_dove,
     "Trump to Putin: end the war",
     "North Korea halts military aid to Russia as Kyiv strikes deepen."),
    ("EUROPE", (46, 110, 78), draw_bank,
     "De Cos picked as next ECB chief",
     "Spain's Pablo Hernandez de Cos to lead the European Central Bank."),
    ("HEALTH", (122, 62, 150), draw_virus,
     "Ebola cases pass 12,000",
     "Outbreak toll nears 5,900 dead as fighting disrupts aid deliveries."),
    ("BRITAIN", (90, 98, 112), draw_people,
     "UK net migration falls to 77,000",
     "Lowest since 1997, down from a record 944,000 in 2023."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.rectangle([0, 168, W, 174], fill=GOLD)
    f_kicker = font(SANS_B, 26)
    f_date = font(SERIF_B, 54)
    f_sub = font(SANS, 27)
    d.text((48, 26), "THE WORLD IN ONE DAY", font=f_kicker, fill=GOLD)
    d.text((48, 58), "FRIDAY 27 NOVEMBER 2026", font=f_date, fill=WHITE)
    d.text((48, 128), "Six stories that shaped the day  •  as reported on 27 November",
           font=f_sub, fill=(190, 200, 214))

    # ---- story grid: 2 columns x 3 rows ----
    margin, gap = 28, 20
    top = 196
    cell_w = (W - 2 * margin - gap) // 2
    cell_h = 246
    f_tag = font(SANS_B, 22)
    f_head = font(SANS_B, 31)
    f_body = font(SANS, 24)

    for i, (tag, accent, icon, head, body) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (cell_w + gap)
        y0 = top + row * (cell_h + gap)
        d.rounded_rectangle([x0, y0, x0 + cell_w, y0 + cell_h], radius=18,
                            fill=WHITE, outline=(214, 210, 198), width=2)
        d.rounded_rectangle([x0, y0, x0 + cell_w, y0 + 10], radius=5, fill=accent)
        # icon in a tinted circle
        icx, icy, r = x0 + 74, y0 + 78, 52
        d.ellipse([icx - r, icy - r, icx + r, icy + r], fill=(238, 240, 244))
        icon(d, icx, icy, 62, accent)
        tx = x0 + 146
        d.text((tx, y0 + 30), tag, font=f_tag, fill=accent)
        head_lines = wrap(d, head, f_head, cell_w - 146 - 24)
        y = y0 + 62
        for line in head_lines[:2]:
            d.text((tx, y), line, font=f_head, fill=INK)
            y += 38
        body_lines = wrap(d, body, f_body, cell_w - 28)
        y = y0 + 148
        for line in body_lines[:3]:
            d.text((x0 + 28, y), line, font=f_body, fill=MUTED)
            y += 31

    # ---- footer ----
    fy = H - 44
    f_foot = font(SANS, 22)
    d.text((48, fy), "Sources: Reuters, BBC, AP, 10things.news",
           font=f_foot, fill=MUTED)
    d.text((W - 48 - d.textlength("27 . 11 . 2026", font=f_foot), fy),
           "27 . 11 . 2026", font=f_foot, fill=MUTED)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
