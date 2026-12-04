#!/usr/bin/env python3
"""The World in One Day — Thursday 3 December 2026.
45 dated stories: 3 hero scenes + 10 drawn cards + 32 briefs.
Renders entry.png at 1024x1024. All scenes drawn in code.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234); INK = (20, 24, 29); NAVY = (16, 35, 59)
RED = (192, 57, 43); CARD = (255, 253, 247); BORDER = (214, 205, 186)
MUTED = (92, 96, 104); ORANGE = (245, 124, 0); GOLD = (255, 176, 66)
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def font(path, size): return ImageFont.truetype(path, int(size))

# place, headline, body, source, status, stat, icon, colour, map (fx, fy)
DRAWN = [
 ("KYIV, UKRAINE", "Russian strike on Obolon Oasis mall kills 5",
  "31+ hurt, metro shut. Daytime drone after the all-clear — 3rd straight day of daylight strikes.",
  "AP / Kyiv Post", "CONFIRMED", "5 dead", "hero_kyiv", (192, 57, 43), (0.565, 0.27)),
 ("GLOBAL CLIMATE", "November first month past 2°C, at +2.05°C",
  "Copernicus preliminary monthly record. WHY: one month is not the Paris long-term average.",
  "AP / Copernicus", "REPORTED", "+2.05°C", "hero_climate", (214, 110, 30), (0.47, 0.16)),
 ("NEW DELHI, INDIA", "India lower house to grow 543 to 850 seats",
  "Upper house voted 177–65; a third for women. WHY: states must still ratify the change.",
  "BBC / The Hindu", "OFFICIAL", "850", "hero_india", (31, 111, 139), (0.685, 0.44)),
 ("RIYADH, SAUDI", "Houthi debris hits Riyadh tower",
  "Missile debris at 01:59 UTC hurt 4. WHY: the war reaches the Saudi capital.",
  "AP", "OFFICIAL", "01:59", "tower", (146, 64, 14), (0.605, 0.40)),
 ("TIANJIN", "Kim wraps 3-day China visit",
  "Port and factory tour; home by armoured train. WHY: Beijing–Pyongyang ties on show.",
  "AP", "CONFIRMED", "3 days", "train", (120, 53, 15), (0.79, 0.33)),
 ("KATHMANDU", "Nepal declares 3,915 missing dead",
  "3,292 Nepalis + 623 foreigners from August floods. WHY: families can now claim aid.",
  "AP / CNN", "OFFICIAL", "3,915", "waves", (14, 116, 144), (0.715, 0.38)),
 ("GAZA", "Storm floods 67 Gaza tent camps",
  "4,902 families hit; a boy of five drowned. WHY: winter exposes the shelter crisis.",
  "Anadolu", "REPORTED", "67 camps", "tent", (37, 99, 235), (0.565, 0.38)),
 ("ADDIS ABABA", "Ethiopia votes to turn presidential",
  "Both houses back an executive presidency. WHY: Abiy's Apr 2027 target reshapes power.",
  "Reuters", "OFFICIAL", "Apr 2027", "ballot", (22, 101, 52), (0.575, 0.58)),
 ("WASHINGTON", "US jobless claims fall to 181,000",
  "Lowest since 1969. WHY: labour market stays tight despite cooling forecasts.",
  "AP / Labor", "OFFICIAL", "181,000", "chart", (30, 64, 175), (0.185, 0.33)),
 ("BRUSSELS", "EU curbs Russian visas in 8 steps",
  "Ministers tighten entry rules. WHY: answer to sabotage and hybrid-attack fears.",
  "AP / EU", "OFFICIAL", "8 steps", "passport", (67, 56, 202), (0.50, 0.26)),
 ("MARKETS", "Bitcoin slides 14% to $50,800",
  "Crypto bellwether drops sharply. WHY: risk appetite cracks across markets.",
  "Markets", "REPORTED", "-14%", "bitcoin", (180, 83, 9), (0.30, 0.62)),
 ("PACIFIC", "El Niño strongest since 1950",
  "WMO flags a record event. WHY: rain, crop and heat risks run into 2027.",
  "WMO", "OFFICIAL", "since '50", "elnino", (194, 65, 12), (0.075, 0.56)),
 ("SUDAN", "19m in acute hunger in Sudan",
  "UN: war and blocked aid push toward famine. WHY: among the world's worst crises.",
  "UN", "OFFICIAL", "19m", "wheat", (161, 98, 7), (0.55, 0.50)),
]

# place, text, source, status  (stories 14-45)
BRIEFS = [
 ("EARTH ORBIT", "Europa Clipper flyby 20:14 UTC, 3,200 km from Earth.", "AP", "CONFIRMED"),
 ("COPENHAGEN", "Denmark joins France nuclear pact; no warheads hosted.", "Reuters", "OFFICIAL"),
 ("WASHINGTON", "Senate questions Nvidia chief Huang on China chip diversion.", "AP", "CONFIRMED"),
 ("BELGRADE", "Serbia arrests 2 Russians in $294m crypto case.", "Reports", "REPORTED"),
 ("SEOUL", "Kim Keon Hee 5-year jail term becomes final.", "Reports", "CONFIRMED"),
 ("DR CONGO", "Rebels advance; 1,725 flee into Burundi.", "Reports", "REPORTED"),
 ("MACKAY", "M5.3 quake shakes the Mackay coast, Australia.", "Reports", "CONFIRMED"),
 ("PAPUA", "Mob violence leaves 17 dead in Papua.", "Reports", "REPORTED"),
 ("JAKARTA", "Prabowo touts $200bn rare-earth push.", "Reports", "REPORTED"),
 ("MEXICO", "4 mayors killed amid extortion wave.", "Reports", "REPORTED"),
 ("WORLD CHESS", "Game 8 drawn; Sindarov leads 5–3.", "Reports", "CONFIRMED"),
 ("SAUDI / SYRIA", "Saudi navy chief among 4 officers killed.", "Reports", "REPORTED"),
 ("PAKISTAN", "Roadside bomb kills 4.", "Reports", "REPORTED"),
 ("WASHINGTON", "Syria troop deal reached.", "Reports", "REPORTED"),
 ("GAZA", "500 could deploy within 60 days.", "Reports", "REPORTED"),
 ("ISRAEL", "Eisenkot gains lawmakers.", "Reports", "REPORTED"),
 ("BEIRUT", "Hezbollah supporters clash in Beirut.", "Reports", "REPORTED"),
 ("HORMUZ", "Iran mine claim; US doubts it.", "Iran / US", "CLAIM"),
 ("HAITI", "Forces retake Carrefour plant.", "Reports", "REPORTED"),
 ("BRUSSELS", "EU presses Meta over AI scam ads.", "Reports", "REPORTED"),
 ("WALL STREET", "Nasdaq rises 0.3% by the close.", "Markets", "REPORTED"),
 ("TOKYO", "Yen breaches 161.", "Markets", "REPORTED"),
 ("MARKETS", "BHP–Lundin approve $8.7bn copper deal.", "Markets", "REPORTED"),
 ("KUALA LUMPUR", "Court acquits ex-PM Muhyiddin.", "Reports", "CONFIRMED"),
 ("LAHIJ, YEMEN", "Drone kills 4 children in Lahij.", "Reports", "REPORTED"),
 ("MOSCOW", "Russia claims 918 Ukrainian drones downed.", "Russia", "CLAIM"),
 ("BERLIN", "Germany summons Russian envoy.", "Reports", "REPORTED"),
 ("VATICAN", "Many nuns and friars abused.", "Reports", "REPORTED"),
 ("WASHINGTON", "Trump permits overhaul announced.", "Reports", "REPORTED"),
 ("LUGANO", "OSCE ministers meet on Ukraine.", "Reports", "REPORTED"),
 ("PLESETSK", "Soyuz lofts Rassvet.", "Reports", "CONFIRMED"),
 ("DHAKA", "Arrest warrant for Hasina issued.", "Reports", "REPORTED"),
]

NUMBERS = [("5 dead", "KYIV MALL", 1), ("+2.05°C", "NOVEMBER", 2),
           ("850", "INDIA SEATS", 3), ("3,915", "NEPAL DEAD", 6),
           ("181,000", "US CLAIMS", 9), ("$50,800", "BITCOIN -14%", 11)]
LEGEND = ["Kyiv", "Climate", "India", "Riyadh", "Tianjin", "Nepal", "Gaza",
          "Ethiopia", "Washington", "Brussels", "Bitcoin", "El Niño", "Sudan"]

def wrap(d, text, fnt, max_w, max_lines=3):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur); cur = w
            if len(lines) == max_lines: break
    if cur and len(lines) < max_lines: lines.append(cur)
    return lines[:max_lines]

def fit(d, text, path, size, max_w):
    while size > 8 and d.textlength(text, font=font(path, size)) > max_w:
        size -= 1
    return font(path, size)

def pin(d, cx, cy, colour, r=4):
    d.ellipse([cx-r, cy-r-3, cx+r, cy+r-3], fill=colour)
    d.polygon([(cx-r+1, cy+1), (cx+r-1, cy+1), (cx, cy+r+5)], fill=colour)
    d.ellipse([cx-1.6, cy-4.6, cx+1.6, cy-1.4], fill=(255, 255, 255))

def chip(d, x_right, y, status, colour):
    f = font(SANS_B, 9)
    w = d.textlength(status, font=f) + 10
    d.rounded_rectangle([x_right-w, y, x_right, y+14], 7, fill=colour)
    d.text((x_right-w/2, y+7), status, font=f, fill=(255, 255, 255), anchor="mm")
    return w

def scene(d, kind, cx, cy, c):
    s = 3
    if kind == "tower":
        d.rectangle([cx-11, cy-22, cx+11, cy+21], outline=c, width=s)
        for dy in (-14, -6, 2, 10): d.line([cx-11, cy+dy, cx+11, cy+dy], fill=c, width=2)
        d.line([cx, cy-22, cx, cy-27], fill=c, width=2)
        for dx, dy in ((-20, -16), (-16, -6), (18, 14), (21, 20)):
            d.ellipse([cx+dx-2, cy+dy-2, cx+dx+2, cy+dy+2], fill=c)
        d.line([cx-24, cy-22, cx-14, cy-12], fill=c, width=s)
    elif kind == "train":
        d.rounded_rectangle([cx-24, cy-13, cx+14, cy+9], 4, outline=c, width=s)
        d.polygon([(cx+14, cy-7), (cx+25, cy+1), (cx+14, cy+9)], outline=c, width=s)
        for dx in (-17, -7, 3): d.rectangle([cx+dx-3, cy-9, cx+dx+3, cy-2], fill=c)
        d.line([cx-26, cy+17, cx+26, cy+17], fill=c, width=s)
        for dx in (-15, 10): d.ellipse([cx+dx-4, cy+9, cx+dx+4, cy+17], fill=c)
        d.arc([cx-24, cy-24, cx-8, cy-12], 180, 330, fill=c, width=2)
    elif kind == "waves":
        for row, dy in enumerate((-4, 6, 16)):
            pts = [(cx-25+i*5, cy+dy+4*math.sin(i*1.1+row)) for i in range(11)]
            d.line(pts, fill=c, width=s)
        d.polygon([(cx-9, cy-12), (cx, cy-23), (cx+9, cy-12)], outline=c, width=s)
        d.rectangle([cx-7, cy-12, cx+7, cy-5], outline=c, width=2)
    elif kind == "tent":
        for ox, sc in ((-16, 0.75), (13, 1.0)):
            d.polygon([(cx+ox, cy-17*sc), (cx+ox-17*sc, cy+16), (cx+ox+17*sc, cy+16)],
                      outline=c, width=s)
            d.polygon([(cx+ox, cy-2), (cx+ox-6, cy+16), (cx+ox+6, cy+16)], outline=c, width=2)
        for dx in (-24, 24): d.line([cx+dx, cy-22, cx+dx-4, cy-13], fill=c, width=2)
    elif kind == "ballot":
        d.rectangle([cx-19, cy-1, cx+19, cy+19], outline=c, width=s)
        d.line([cx-10, cy+6, cx+10, cy+6], fill=c, width=s)
        d.rectangle([cx-9, cy-22, cx+9, cy-4], outline=c, width=s)
        d.line([cx-5, cy-13, cx-1, cy-8], fill=c, width=s)
        d.line([cx-1, cy-8, cx+6, cy-17], fill=c, width=s)
    elif kind == "chart":
        d.line([cx-21, cy-20, cx-21, cy+19], fill=c, width=s)
        d.line([cx-21, cy+19, cx+23, cy+19], fill=c, width=s)
        pts = [(cx-16, cy-15), (cx-7, cy-7), (cx+2, cy-10), (cx+15, cy+9)]
        d.line(pts, fill=c, width=s)
        d.polygon([(cx+15, cy+15), (cx+21, cy+7), (cx+11, cy+6)], fill=c)
        d.text((cx+8, cy-19), "1969", font=font(SANS_B, 10), fill=c)
    elif kind == "passport":
        d.rounded_rectangle([cx-14, cy-22, cx+14, cy+22], 3, outline=c, width=s)
        d.ellipse([cx-8, cy-15, cx+8, cy+1], outline=c, width=2)
        d.line([cx-9, cy+9, cx+9, cy+9], fill=c, width=2)
        d.line([cx-9, cy+15, cx+4, cy+15], fill=c, width=2)
        d.line([cx-24, cy+14, cx-15, cy+5], fill=c, width=s)
        d.line([cx-15, cy+14, cx-24, cy+5], fill=c, width=s)
    elif kind == "bitcoin":
        d.ellipse([cx-18, cy-18, cx+18, cy+18], outline=c, width=s)
        d.ellipse([cx-13, cy-13, cx+13, cy+13], outline=c, width=2)
        d.text((cx, cy-1), "B", font=font(SANS_B, 21), fill=c, anchor="mm")
        d.line([cx+19, cy+8, cx+26, cy+17], fill=RED, width=s)
        d.polygon([(cx+26, cy+20), (cx+27, cy+11), (cx+20, cy+14)], fill=RED)
    elif kind == "elnino":
        d.ellipse([cx+3, cy-23, cx+22, cy-4], outline=c, width=s)
        for a in range(0, 360, 45):
            r = math.radians(a)
            d.line([cx+12+13*math.cos(r), cy-13+13*math.sin(r),
                    cx+12+17*math.cos(r), cy-13+17*math.sin(r)], fill=c, width=2)
        for row, dy in enumerate((6, 16)):
            pts = [(cx-26+i*5, cy+dy+4*math.sin(i*1.2+row*2)) for i in range(11)]
            d.line(pts, fill=c, width=s)
    elif kind == "wheat":
        d.line([cx, cy+14, cx, cy-21], fill=c, width=s)
        for dy in (-16, -7, 2):
            d.line([cx, cy+dy, cx-12, cy+dy-8], fill=c, width=s)
            d.line([cx, cy+dy, cx+12, cy+dy-8], fill=c, width=s)
        d.arc([cx-20, cy+4, cx+20, cy+30], 0, 180, fill=c, width=s)
        d.line([cx-20, cy+17, cx+20, cy+17], fill=c, width=2)

def hero_kyiv(d, x, y, w, h, c):
    # mall block left, metro entrance centre, fire truck right
    d.rectangle([x+14, y+26, x+150, y+h-14], fill=(226, 232, 240), outline=c, width=3)
    d.rectangle([x+14, y+26, x+150, y+46], fill=c)
    d.text((x+82, y+36), "OASIS MALL", font=font(SANS_B, 13), fill=(255, 255, 255), anchor="mm")
    for r in range(2):
        for i in range(5):
            wx, wy = x+24+i*26, y+54+r*22
            broken = (r, i) in ((0, 2), (0, 3), (1, 3))
            d.rectangle([wx, wy, wx+17, wy+14],
                        fill=(60, 60, 66) if broken else (168, 196, 220), outline=c, width=1)
            if broken: d.line([wx, wy, wx+17, wy+14], fill=(240, 240, 240), width=2)
    for ox, oy, r in ((95, 18, 13), (122, 12, 16), (148, 20, 11)):
        d.ellipse([x+ox-r, y+oy-r, x+ox+r, y+oy+r], fill=(120, 124, 132))
    d.rectangle([x+168, y+58, x+208, y+h-14], outline=(30, 90, 160), width=3)
    d.ellipse([x+178, y+34, x+198, y+54], fill=(30, 90, 160))
    d.text((x+188, y+44), "M", font=font(SANS_B, 14), fill=(255, 255, 255), anchor="mm")
    for i in range(3):
        d.line([x+172, y+72+i*9, x+204, y+72+i*9], fill=(30, 90, 160), width=3)
    d.text((x+188, y+h-22), "METRO", font=font(SANS_B, 9), fill=(30, 90, 160), anchor="mm")
    tx, ty = x+218, y+h-42
    d.rectangle([tx, ty, tx+62, ty+24], fill=RED)
    d.rectangle([tx+62, ty+8, tx+84, ty+24], fill=(160, 40, 30))
    d.rectangle([tx+66, ty+11, tx+78, ty+19], fill=(190, 220, 240))
    d.line([tx+6, ty, tx+52, ty-26], fill=(90, 90, 96), width=4)
    for i in range(5):
        d.line([tx+10+i*10, ty-4-i*5, tx+16+i*10, ty-1-i*5], fill=(90, 90, 96), width=2)
    for wx in (tx+14, tx+66):
        d.ellipse([wx-8, ty+18, wx+8, ty+34], fill=(30, 30, 34))
        d.ellipse([wx-3, ty+23, wx+3, ty+29], fill=(200, 200, 200))
    d.line([x+8, y+h-13, x+w-8, y+h-13], fill=(120, 120, 120), width=2)

def hero_climate(d, x, y, w, h, c):
    ax, ay, aw, ah = x+44, y+14, w-78, h-44
    d.line([ax, ay, ax, ay+ah], fill=INK, width=2)
    d.line([ax, ay+ah, ax+aw, ay+ah], fill=INK, width=2)
    for lab, frac in (("1900", 0.0), ("1950", 0.4), ("2000", 0.8), ("2026", 1.0)):
        tx = ax + frac*aw
        d.line([tx, ay+ah, tx, ay+ah+5], fill=INK, width=2)
        d.text((tx, ay+ah+8), lab, font=font(SANS_B, 10), fill=MUTED, anchor="ma")
    y2 = ay + ah*0.28
    for sx in range(int(ax), int(ax+aw), 12):
        d.line([sx, y2, sx+7, y2], fill=RED, width=2)
    d.text((ax+5, y2+3), "2°C line", font=font(SANS_B, 11), fill=RED)
    pts = []
    for i in range(41):
        t = i/40
        v = 0.08 + 0.55*t*t + 0.06*math.sin(t*22)
        pts.append((ax+t*aw, ay+ah-v*ah))
    d.line(pts, fill=c, width=4)
    ex, ey = pts[-1]
    d.ellipse([ex-6, ey-6, ex+6, ey+6], fill=RED)
    d.text((ex-4, ey-24), "+2.05°C", font=font(SANS_B, 17), fill=RED, anchor="ra")

def hero_india(d, x, y, w, h, c):
    cx, cy = x+w/2, y+h-16
    rows = [(42, 12), (57, 16), (72, 20), (87, 24), (102, 28), (117, 32)]
    for ri, (r, n) in enumerate(rows):
        for i in range(n):
            a = math.pi * (i/(n-1))
            px, py = cx-r*math.cos(a), cy-r*math.sin(a)*0.60
            added = ri >= 4
            d.ellipse([px-4, py-4, px+4, py+4], fill=ORANGE if added else c)
    d.rounded_rectangle([cx-72, cy-46, cx+72, cy+2], 8, fill=(255, 253, 247),
                        outline=BORDER, width=1)
    d.ellipse([cx-58, cy-9, cx-50, cy-1], fill=ORANGE)
    d.ellipse([cx+34, cy-9, cx+42, cy-1], fill=c)
    d.text((cx, cy-30), "543 → 850", font=font(SERIF_B, 24), fill=INK, anchor="mm")
    d.text((cx, cy-12), "seats · orange = added", font=font(SANS_B, 10), fill=MUTED, anchor="mm")
    d.text((x+w-14, y+6), "⅓ women", font=font(SANS_B, 11), fill=c, anchor="ra")

HERO = {"hero_kyiv": hero_kyiv, "hero_climate": hero_climate, "hero_india": hero_india}

# time, label, story number — Thursday 3 Dec 2026 in UTC, left to right
TIMELINE = [
    ("01:59", "Riyadh debris hits tower", 4),
    ("MORNING", "Kyiv mall strike kills 5", 1),
    ("177–65", "India lower-house vote", 3),
    ("15:00", "Huang at the Senate", 16),
    ("20:14", "Europa Clipper flyby", 14),
]

def timeline_band(d, mx, my, mh):
    """Clean UTC timeline replacing the cramped world-map pin band."""
    d.rounded_rectangle([mx, my, W-mx, my+mh], 8, fill=NAVY)
    d.text((mx+14, my+7), "THURSDAY", font=font(SANS_B, 13), fill=GOLD)
    d.text((mx+14, my+23), "IN UTC →", font=font(SANS_B, 13), fill=(255, 255, 255))
    d.text((mx+14, my+43), "● = story no.", font=font(SANS_B, 9), fill=(170, 188, 212))
    d.line([mx+126, my+8, mx+126, my+mh-8], fill=(52, 84, 124), width=1)
    area_x, area_w = mx+134, W-mx-(mx+134)
    step = area_w/len(TIMELINE)
    centres = [area_x+step*(i+0.5) for i in range(len(TIMELINE))]
    line_y = my+30
    d.line([centres[0], line_y, centres[-1]+14, line_y], fill=(52, 84, 124), width=3)
    d.polygon([(centres[-1]+14, line_y-5), (centres[-1]+14, line_y+5),
               (centres[-1]+24, line_y)], fill=(52, 84, 124))
    for cx, (when, label, story_no) in zip(centres, TIMELINE):
        d.text((cx, my+5), when, font=font(SANS_B, 16), fill=GOLD, anchor="ma")
        d.ellipse([cx-10, line_y-10, cx+10, line_y+10], fill=ORANGE,
                  outline=(255, 255, 255), width=1)
        d.text((cx, line_y), str(story_no), font=font(SANS_B, 9),
               fill=(255, 255, 255), anchor="mm")
        lf = fit(d, label, SANS_B, 11, step-8)
        d.text((cx, my+43), label, font=lf, fill=(235, 240, 248), anchor="ma")

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # header
    d.rectangle([0, 0, W, 66], fill=NAVY)
    d.text((14, 6), "THE WORLD IN ONE DAY · 45 STORIES · WHY EACH MATTERS",
           font=font(SANS_B, 13), fill=GOLD)
    d.text((12, 22), "Thursday 3 December 2026", font=font(SERIF_B, 38), fill=(255, 255, 255))
    d.rounded_rectangle([852, 14, 1010, 52], 8, fill=RED)
    d.text((931, 26), "45 STORIES", font=font(SANS_B, 17), fill=(255, 255, 255), anchor="mm")
    d.text((931, 44), "13 drawn · 32 briefs", font=font(SANS_B, 10), fill=(255, 220, 210), anchor="mm")
    # numbers strip
    y = 70
    d.rectangle([0, y, W, y+38], fill=(255, 248, 230))
    d.line([0, y+38, W, y+38], fill=BORDER, width=1)
    cell = W/6
    for i, (num, lab, story_no) in enumerate(NUMBERS):
        cx = i*cell + cell/2
        if i: d.line([i*cell, y+5, i*cell, y+33], fill=BORDER, width=1)
        nf = fit(d, num, SERIF_B, 25, cell-34)
        nw = d.textlength(num, font=nf)
        d.text((cx-nw/2-6, y+3), num, font=nf, fill=NAVY)
        d.ellipse([cx+nw/2-2, y+4, cx+nw/2+14, y+20], fill=RED)
        d.text((cx+nw/2+6, y+12), str(story_no), font=font(SANS_B, 10),
               fill=(255, 255, 255), anchor="mm")
        d.text((cx, y+28), lab, font=font(SANS_B, 9), fill=MUTED, anchor="ma")
    # hero row
    mx, gap = 12, 6
    cw3 = (W-2*mx-2*gap)/3
    hy, hh = 112, 182
    for i in range(3):
        place, head, body, src, status, stat, icon, colour, _ = DRAWN[i]
        x = mx + i*(cw3+gap)
        d.rounded_rectangle([x, hy, x+cw3, hy+hh], 8, fill=CARD, outline=BORDER, width=1)
        tint = tuple(int(v+(255-v)*0.88) for v in colour)
        d.rounded_rectangle([x+1, hy+1, x+cw3-1, hy+92], 8, fill=tint)
        d.rectangle([x+1, hy+82, x+cw3-1, hy+92], fill=tint)
        HERO[icon](d, x+4, hy+3, cw3-8, 87, colour)
        d.ellipse([x+8, hy+8, x+30, hy+30], fill=colour)
        d.text((x+19, hy+19), str(i+1), font=font(SANS_B, 13), fill=(255, 255, 255), anchor="mm")
        ty = hy+96
        pin(d, x+14, ty+7, colour)
        d.text((x+23, ty), f"3 DEC · {place}", font=font(SANS_B, 11), fill=MUTED)
        chip(d, x+cw3-8, ty-1, status, colour)
        ty += 15
        for line in wrap(d, head, font(SERIF_B, 20), cw3-20, 2):
            d.text((x+10, ty), line, font=font(SERIF_B, 20), fill=INK); ty += 21
        for line in wrap(d, f"{body} · {src}", font(SANS, 12), cw3-20, 2):
            d.text((x+10, ty), line, font=font(SANS, 12), fill=(52, 58, 66)); ty += 13.5
    # drawn cards 5 x 2
    cw5 = (W-2*mx-4*gap)/5
    cy0, chh = hy+hh+6, 134
    for j in range(10):
        i = j+3
        place, head, body, src, status, stat, icon, colour, _ = DRAWN[i]
        x = mx + (j % 5)*(cw5+gap); y = cy0 + (j//5)*(chh+gap)
        d.rounded_rectangle([x, y, x+cw5, y+chh], 8, fill=CARD, outline=BORDER, width=1)
        tint = tuple(int(v+(255-v)*0.88) for v in colour)
        d.rounded_rectangle([x+1, y+1, x+cw5-1, y+42], 8, fill=tint)
        d.rectangle([x+1, y+34, x+cw5-1, y+42], fill=tint)
        scene(d, icon, x+42, y+21, colour)
        sf = fit(d, stat, SERIF_B, 21, 86)
        d.text((x+cw5-8, y+10), stat, font=sf, fill=colour, anchor="ra")
        d.ellipse([x+6, y+5, x+24, y+23], fill=colour)
        d.text((x+15, y+14), str(i+1), font=font(SANS_B, 11), fill=(255, 255, 255), anchor="mm")
        ty = y+46
        pin(d, x+13, ty+6, colour, r=3.5)
        mf = fit(d, f"3 DEC · {place}", SANS_B, 10, cw5-76)
        d.text((x+21, ty), f"3 DEC · {place}", font=mf, fill=MUTED)
        chip(d, x+cw5-6, ty-1, status, colour)
        ty += 14
        for line in wrap(d, head, font(SERIF_B, 16), cw5-16, 2):
            d.text((x+8, ty), line, font=font(SERIF_B, 16), fill=INK); ty += 17
        ty = y+chh-38
        for line in wrap(d, f"{body} · {src}", font(SANS, 11), cw5-16, 3):
            d.text((x+8, ty), line, font=font(SANS, 11), fill=(52, 58, 66)); ty += 12
    # UTC timeline band (replaces the cramped map-pin band)
    my = cy0 + 2*chh + gap + 6
    mh = 60
    timeline_band(d, mx, my, mh)
    # briefs 4 x 8
    by = my+mh+6
    footer_h = 44
    bh = (H-footer_h-by-7*4)/8
    cw4 = (W-2*mx-3*gap)/4
    for j, (place, text, src, status) in enumerate(BRIEFS):
        x = mx + (j % 4)*(cw4+gap); y = by + (j//4)*(bh+4)
        d.rounded_rectangle([x, y, x+cw4, y+bh], 6, fill=CARD, outline=BORDER, width=1)
        d.rectangle([x, y+4, x+4, y+bh-4], fill=ORANGE if status == "CLAIM" else NAVY)
        d.text((x+9, y+3), f"{j+14} · {place}", font=font(SANS_B, 11), fill=NAVY)
        meta = f"{src} · {status}"
        d.text((x+cw4-7, y+4), meta, font=font(SANS_B, 9),
               fill=RED if status == "CLAIM" else MUTED, anchor="ra")
        ty = y+16
        for line in wrap(d, text, font(SANS, 11), cw4-16, 2):
            d.text((x+9, ty), line, font=font(SANS, 11), fill=INK); ty += 11.5
    # date-check footer, two orange bold lines
    d.rectangle([0, H-footer_h, W, H], fill=ORANGE)
    d.text((14, H-footer_h+4), "DATE CHECK — ALL 45 STORIES DATED THURSDAY 3 DECEMBER 2026",
           font=font(SANS_B, 17), fill=(30, 18, 0))
    d.text((14, H-footer_h+26), "Stories from other dates were excluded · source + status on every story · "
           "CONFIRMED verified / OFFICIAL authority / REPORTED attributed / CLAIM unverified",
           font=font(SANS_B, 11), fill=(60, 32, 0))
    img.save("entry.png", optimize=True)
    print("saved", img.size, "drawn", len(DRAWN), "briefs", len(BRIEFS),
          "total", len(DRAWN)+len(BRIEFS), "brief_h", round(bh, 1))

if __name__ == "__main__":
    main()
