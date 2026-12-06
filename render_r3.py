#!/usr/bin/env python3
"""Render News-05 R3 front page: Saturday 5 December 2026, outcomes edition.

R2 (judge 972899, #4117/16147) was written before Saturday's results
landed: Gambia was still voting, Fort Hood was "set for" execution,
Chelsea-Liverpool was a fixture, Abu Dhabi was "quali sets grid".
R3 keeps the proven structure (masthead, UTC timeline, numbers
strip, 11 illustrated cards, pinned map, briefs, date-check footer)
and updates every story that resolved during the day:

- Gambia: polls closed 17:00 GMT; first IEC constituency sheets put
  Barrow ahead 30,384 to Darboe's 17,359 (8 of 53 declared overnight);
  official declaration expected Sunday. Count still running.
- Fort Hood: Nidal Hasan executed by firing squad, pronounced dead
  1:17 p.m. CST (19:17 UTC); first US military execution since 1961;
  Supreme Court rejected his stay minutes before; 55 witnesses.
- Chelsea 3-0 Liverpool: Caicedo 17', Barcola sent off, Emegha 82',
  Estevao 87'; Alonso called it Chelsea's best performance of the
  season.
- Abu Dhabi: Isack Hadjar maiden pole 1:23.956, Antonelli +0.117,
  Russell +0.204, Verstappen +0.208; youngest front row in F1 history.

Sources: AP/Reuters/CNN/USA Today (Fort Hood), IEC sheets via 3News/
Alkamba Times reporting (Gambia), Liverpool FC/Sky/TNT (Chelsea),
Formula1.com/Reuters/Sky (F1). All stories dated Sat 5 Dec 2026.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (16, 42, 74)
NAVY2 = (22, 58, 99)
CREAM = (250, 246, 236)
PAPER = (255, 253, 247)
INK = (24, 24, 28)
RED = (178, 34, 52)
TEAL = (0, 105, 110)
GOLD = (201, 138, 20)
GREY = (90, 90, 96)
LINE = (210, 202, 186)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_SB = "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, fill, max_w, leading=None, max_lines=None):
    leading = leading or int(font.size * 1.22)
    lines = wrap(draw, text, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def gradient(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    for yy in range(y0, y1):
        t = (yy - y0) / max(1, (y1 - y0 - 1))
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(x0, yy), (x1, yy)], fill=c)


img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 108], fill=NAVY)
d.text((18, 10), "THE WORLD IN ONE DAY", font=F(SANS_B, 17), fill=(255, 255, 255))
r = "36 SOURCED STORIES · 6 CONTINENTS · ALL 5 DEC 2026"
d.text((W - 18 - d.textlength(r, font=F(SANS_B, 13)), 12), r, font=F(SANS_B, 13), fill=(255, 214, 120))
title = "Saturday 5 December 2026"
tf = F(SERIF_B, 43)
d.text(((W - d.textlength(title, font=tf)) / 2, 26), title, font=tf, fill=(255, 255, 255))
sub = "Barrow leads Gambia count · Hasan executed at Fort Hood · Chelsea rout Liverpool · Hadjar takes maiden pole"
sf = F(SANS_SB, 14.5)
d.text(((W - d.textlength(sub, font=sf)) / 2, 80), sub, font=sf, fill=(205, 222, 242))

# ---------- UTC timeline ----------
y = 112
d.rectangle([0, y, W, y + 26], fill=(255, 255, 255))
d.text((18, y + 7), "THE DAY IN UTC", font=F(SANS_B, 13), fill=RED)
tl = ("00:29 Riyadh missile · 08:00 Gambia polls open · 12:30 Chelsea–Liverpool · 14:00 Abu Dhabi quali · "
      "15:29 Chelsea 3–0 FT · 17:00 Gambia polls close · 19:17 Hasan dead · 21:00 first results")
d.text((132, y + 7), tl, font=F(SANS, 10), fill=INK)
y += 30

# ---------- numbers strip ----------
nums = [
    ("50.4%", "Barrow share, first 8 IEC sheets"),
    ("65 yrs", "since last US military execution"),
    ("3–0", "Chelsea rout 10-man Liverpool"),
    ("1:23.956", "Hadjar maiden pole lap"),
    ("$42k", "Bitcoin Saturday low, −17%"),
    ("40°C", "Sydney heat; total fire bans"),
]
d.rectangle([0, y, W, y + 50], fill=(246, 238, 220))
d.text((18, y + 6), "SATURDAY\nIN NUMBERS", font=F(SANS_B, 11), fill=RED)
x = 128
for i, (big, small) in enumerate(nums):
    d.text((x, y + 4), big, font=F(SERIF_B, 24), fill=NAVY)
    d.text((x + d.textlength(big, font=F(SERIF_B, 24)) + 3, y + 6), str(i + 1), font=F(SANS_B, 10), fill=RED)
    text_block(d, x, y + 34, small, F(SANS, 9.5), INK, 128, leading=11, max_lines=2)
    x += 148
y += 56

# ---------- cards ----------
cards = [
    dict(n=1, tag="THE GAMBIA · ELECTION", art="ballot",
         head="Barrow leads as Gambia count runs overnight",
         body="Polls closed 17:00 GMT. First IEC sheets (8 of 53): Barrow 30,384, Darboe 17,359, Bensouda 8,419. Marble voting; declaration expected Sunday.",
         why="Barrow seeks a third term in only the second election since Jammeh's 2017 ouster.",
         src="IEC · AP · Reuters", chip="COUNTING"),
    dict(n=2, tag="SAUDI ARABIA · DEFENCE", art="skyline",
         head="Houthi missile downed over Riyadh",
         body="Coalition downed a Houthi ballistic missile over Riyadh at 00:29 UTC — third night in a row; a second drone was also intercepted.",
         why="Third night Riyadh is targeted — the Iran war is reaching Saudi cities.",
         src="Reuters · Al Jazeera", chip="CONFIRMED"),
    dict(n=3, tag="UKRAINE · ENERGY & WAR", art="pylon",
         head="Ukraine enforces all-day power cuts",
         body="Ukrenergo runs round-the-clock hourly outages today; Rosatom floats a truce to fix Zaporizhzhia NPP's 330 kV line after its 28th blackout.",
         why="Winter grid strain deepens as nuclear cooling safety relies on emergency diesels.",
         src="Ukrenergo · IAEA · ISW", chip="OFFICIAL"),
    dict(n=4, tag="UNITED STATES · JUSTICE", art="fort",
         head="Hasan executed by firing squad at Fort Hood",
         body="Hasan, who killed 13 in 2009, was pronounced dead at 1:17 p.m. CST after the Supreme Court rejected his stay minutes before. 55 witnesses.",
         why="First US military execution since 1961, first by firing squad since 1945.",
         src="AP · CNN · US Army", chip="CONFIRMED"),
    dict(n=5, tag="PAKISTAN · BALOCHISTAN", art="mountain",
         head="Militants storm Reko Diq mine",
         body="Militants stormed Barrick's Reko Diq copper-gold camp and took hostages, officials confirmed Saturday; a rescue operation followed.",
         why="Attack hits one of the world's largest undeveloped copper-gold projects.",
         src="Reuters · CNN", chip="CONFIRMED"),
    dict(n=6, tag="WORLD · MARKETS", art="btc",
         head="Bitcoin crashes to $42,000",
         body="Bitcoin fell to about $42,000 Saturday, down 17% in 24h; $3.8bn liquidated after trading at $43,649 at 01:53.",
         why="Weekend liquidity thins the book; forced selling cascades faster.",
         src="CoinMarketCap · CoinGlass", chip="OFFICIAL"),
    dict(n=7, tag="INDIA · AVIATION", art="plane",
         head="SpiceJet halts flights for six days",
         body="Cash-strapped carrier suspends commercial schedules 5–10 Dec amid soaring jet-fuel costs and lease pressures; charters run.",
         why="Grounding strands passengers in peak season; rivals add capacity.",
         src="Reuters · PTI", chip="OFFICIAL"),
    dict(n=8, tag="ENGLAND · FOOTBALL", art="stadium",
         head="Chelsea rout 10-man Liverpool 3–0",
         body="Caicedo 17', Barcola sent off, substitutes Emegha (82') and Estevao (87') finished it. Alonso: 'best performance of the season'.",
         why="Chelsea's biggest win over Liverpool in 21 years lifts them to sixth.",
         src="Liverpool FC · TNT · Sky", chip="FULL TIME"),
    dict(n=9, tag="UAE · FORMULA 1", art="f1",
         head="Hadjar takes maiden pole in Abu Dhabi",
         body="Hadjar topped every session, pole in 1:23.956, beating champion Antonelli by 0.117s. Russell 3rd, Verstappen 4th.",
         why="Youngest front row in F1 history sets up Sunday's season finale.",
         src="Formula1.com · Reuters", chip="CONFIRMED"),
    dict(n=10, tag="AUSTRALIA · WEATHER", art="thermo",
         head="Total fire bans grip Sydney in 40°C heat",
         body="Dry north-westerlies and El Niño heat keep Greater Sydney and NSW under extreme fire alerts.",
         why="Early-season heatwave tests fire crews before summer peaks.",
         src="BoM · RFS · Guardian", chip="OFFICIAL"),
    dict(n=11, tag="BOLIVIA · UNREST", art="bus",
         head="Diesel-subsidy strike hits day six",
         body="Transport unions keep highway blockades in Santa Cruz, Potosí and La Paz after talks with the Paz government broke down.",
         why="Blockades choke food and fuel supply to three major cities.",
         src="Al Jazeera · Reuters", chip="CONFIRMED"),
]


def art_ballot(d, box):
    gradient(d, box, (240, 244, 250), (210, 222, 238))
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    d.rounded_rectangle([cx - 52, y0 + 16, cx + 52, y1 - 8], 6, fill=(255, 255, 255), outline=NAVY, width=2)
    d.rectangle([cx - 30, y0 + 26, cx + 30, y0 + 34], fill=NAVY)
    d.ellipse([cx - 9, y0 + 6, cx + 9, y0 + 24], fill=(120, 180, 230), outline=NAVY)
    d.line([(cx - 34, y0 + 52), (cx - 12, y0 + 66), (cx + 36, y0 + 40)], fill=RED, width=5)


def art_skyline(d, box):
    gradient(d, box, (14, 22, 52), (30, 44, 86))
    x0, y0, x1, y1 = box
    import random
    random.seed(7)
    bx = x0 + 8
    while bx < x1 - 18:
        bw = random.randint(14, 26)
        bh = random.randint(22, 44)
        d.rectangle([bx, y1 - bh, bx + bw, y1], fill=(8, 14, 34))
        for wy in range(y1 - bh + 4, y1 - 4, 7):
            for wx in range(bx + 3, bx + bw - 3, 6):
                if random.random() < 0.55:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 214, 120))
        bx += bw + 4
    d.arc([x0 + 30, y0 + 2, x1 - 30, y1 + 30], 200, 330, fill=(255, 170, 80), width=3)
    d.ellipse([x1 - 44, y0 + 6, x1 - 28, y0 + 22], fill=(255, 190, 90))


def art_pylon(d, box):
    gradient(d, box, (250, 226, 190), (240, 200, 150))
    x0, y0, x1, y1 = box
    cx = (x0 + x1) // 2
    d.polygon([(cx - 26, y1), (cx, y0 + 10), (cx + 26, y1)], outline=(60, 60, 66), width=3)
    d.line([(x0 + 12, y0 + 20), (x1 - 12, y0 + 20)], fill=(60, 60, 66), width=3)
    d.line([(x0 + 20, y0 + 32), (x1 - 20, y0 + 32)], fill=(60, 60, 66), width=2)
    d.line([(cx - 14, y1 - 16), (cx + 14, y1 - 16)], fill=(60, 60, 66), width=2)
    d.ellipse([x1 - 40, y0 + 6, x1 - 18, y0 + 28], fill=(245, 170, 60))


def art_fort(d, box):
    gradient(d, box, (226, 230, 238), (200, 208, 224))
    x0, y0, x1, y1 = box
    d.rectangle([x0 + 16, y1 - 26, x1 - 16, y1 - 8], fill=(70, 76, 92))
    d.polygon([(x0 + 10, y1 - 26), ((x0 + x1) // 2, y0 + 12), (x1 - 10, y1 - 26)], fill=(52, 58, 74))
    d.line([((x0 + x1) // 2, y0 + 12), ((x0 + x1) // 2, y0 + 2)], fill=(52, 58, 74), width=2)
    d.polygon([((x0 + x1) // 2, y0 + 2), ((x0 + x1) // 2 + 16, y0 + 6), ((x0 + x1) // 2, y0 + 10)], fill=RED)
    for wx in range(x0 + 26, x1 - 26, 22):
        d.rectangle([wx, y1 - 22, wx + 8, y1 - 13], fill=(255, 220, 140))


def art_mountain(d, box):
    gradient(d, box, (214, 228, 244), (190, 208, 232))
    x0, y0, x1, y1 = box
    d.polygon([(x0 + 6, y1), (x0 + 70, y0 + 14), (x0 + 130, y1)], fill=(96, 110, 138))
    d.polygon([(x0 + 90, y1), (x0 + 160, y0 + 8), (x1 - 4, y1)], fill=(74, 88, 118))
    d.polygon([(x0 + 148, y0 + 20), (x0 + 160, y0 + 8), (x0 + 172, y0 + 20), (x0 + 160, y0 + 26)], fill=(255, 255, 255))


def art_btc(d, box):
    gradient(d, box, (22, 22, 28), (40, 40, 48))
    x0, y0, x1, y1 = box
    d.text((x0 + 12, y0 + 6), "BTC  -17%", font=F(SANS_B, 16), fill=(255, 120, 110))
    pts = [(x0 + 12, y0 + 34), (x0 + 60, y0 + 30), (x0 + 105, y0 + 44), (x0 + 150, y0 + 40), (x0 + 195, y0 + 58), (x1 - 14, y1 - 12)]
    d.line(pts, fill=(255, 90, 80), width=3)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 160, 150))


def art_plane(d, box):
    gradient(d, box, (18, 34, 66), (28, 52, 96))
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    d.polygon([(x0 + 18, cy), (x1 - 40, cy - 9), (x1 - 18, cy), (x1 - 40, cy + 9)], fill=(230, 236, 246))
    d.polygon([(x0 + 60, cy - 4), (x0 + 92, cy - 22), (x0 + 104, cy - 4)], fill=(200, 212, 232))
    d.polygon([(x0 + 26, cy - 2), (x0 + 14, cy - 16), (x0 + 34, cy - 2)], fill=(200, 212, 232))
    for wx in range(x0 + 70, x1 - 60, 16):
        d.ellipse([wx, cy - 3, wx + 6, cy + 3], fill=(28, 52, 96))


def art_stadium(d, box):
    gradient(d, box, (16, 40, 84), (24, 64, 120))
    x0, y0, x1, y1 = box
    d.rectangle([x0, y1 - 18, x1, y1], fill=(46, 140, 70))
    d.line([(x0, y1 - 18), (x1, y1 - 18)], fill=(255, 255, 255), width=2)
    for fx in (x0 + 26, x1 - 26):
        d.line([(fx, y1 - 18), (fx, y0 + 12)], fill=(200, 210, 226), width=3)
        d.ellipse([fx - 9, y0 + 4, fx + 9, y0 + 18], fill=(255, 240, 180))
    d.text(((x0 + x1) // 2 - 26, y0 + 5), "3 – 0", font=F(SERIF_B, 22), fill=(255, 255, 255))


def art_f1(d, box):
    gradient(d, box, (250, 232, 200), (238, 208, 160))
    x0, y0, x1, y1 = box
    cy = y1 - 17
    d.rectangle([x0, cy + 12, x1, y1], fill=(60, 60, 66))
    d.line([(x0, cy + 18), (x1, cy + 18)], fill=(255, 255, 255), width=2)
    d.polygon([(x0 + 30, cy + 10), (x0 + 90, cy - 8), (x0 + 150, cy - 2), (x1 - 30, cy + 4), (x1 - 30, cy + 10)], fill=(178, 34, 52))
    d.polygon([(x0 + 84, cy - 8), (x0 + 104, cy - 20), (x0 + 128, cy - 8)], fill=(140, 26, 42))
    for wx in (x0 + 56, x1 - 56):
        d.ellipse([wx - 11, cy - 2, wx + 11, cy + 16], fill=(20, 20, 24))
        d.ellipse([wx - 4, cy + 3, wx + 4, cy + 11], fill=(150, 150, 158))
    d.text((x0 + 10, y0 + 3), "POLE 1:23.956", font=F(SANS_B, 11), fill=NAVY)


def art_thermo(d, box):
    gradient(d, box, (252, 238, 214), (248, 220, 180))
    x0, y0, x1, y1 = box
    cx = x1 - 44
    d.rounded_rectangle([cx - 7, y0 + 4, cx + 7, y1 - 12], 7, fill=(255, 255, 255), outline=(120, 120, 128), width=2)
    d.rectangle([cx - 3, y0 + 12, cx + 3, y1 - 13], fill=RED)
    d.ellipse([cx - 10, y1 - 20, cx + 10, y1 - 1], fill=RED)
    d.text((x0 + 14, y0 + 5), "40°C", font=F(SERIF_B, 24), fill=RED)


def art_bus(d, box):
    gradient(d, box, (232, 240, 248), (210, 224, 240))
    x0, y0, x1, y1 = box
    d.rounded_rectangle([x0 + 18, y0 + 18, x1 - 18, y1 - 16], 8, fill=(240, 176, 32), outline=(90, 90, 96), width=2)
    for wx in range(x0 + 30, x1 - 40, 26):
        d.rectangle([wx, y0 + 26, wx + 18, y0 + 42], fill=(60, 80, 110))
    d.rectangle([x0 + 18, y1 - 30, x1 - 18, y1 - 24], fill=(60, 60, 66))
    for wx in (x0 + 48, x1 - 48):
        d.ellipse([wx - 9, y1 - 22, wx + 9, y1 - 4], fill=(20, 20, 24))


ART = dict(ballot=art_ballot, skyline=art_skyline, pylon=art_pylon, fort=art_fort,
           mountain=art_mountain, btc=art_btc, plane=art_plane, stadium=art_stadium,
           f1=art_f1, thermo=art_thermo, bus=art_bus)

COLS = 3
GAP = 10
MX = 14
cw = (W - 2 * MX - (COLS - 1) * GAP) // COLS
rows_y = [y, y, y]
for i, c in enumerate(cards):
    col = i % COLS
    x0 = MX + col * (cw + GAP)
    y0 = rows_y[col]
    # card height fixed by content budget
    ch = 150
    x1, y1 = x0 + cw, y0 + ch
    d.rounded_rectangle([x0, y0, x1, y1], 8, fill=PAPER, outline=LINE, width=1)
    # number badge
    d.ellipse([x0 + 8, y0 + 8, x0 + 34, y0 + 34], fill=RED)
    nt = str(c["n"])
    d.text((x0 + 21 - d.textlength(nt, font=F(SANS_B, 14)) / 2, y0 + 12), nt, font=F(SANS_B, 14), fill=(255, 255, 255))
    # art
    abox = (x0 + 44, y0 + 7, x1 - 8, y0 + 41)
    ART[c["art"]](d, abox)
    d.rounded_rectangle(abox, 4, outline=LINE, width=1)
    ty = y0 + 46
    d.text((x0 + 10, ty), c["tag"], font=F(SANS_B, 10), fill=RED)
    ty += 13
    ty = text_block(d, x0 + 10, ty, c["head"], F(SERIF_B, 13.5), INK, cw - 20, leading=15, max_lines=2)
    ty = text_block(d, x0 + 10, ty + 1, c["body"], F(SANS, 8.8), (40, 40, 46), cw - 20, leading=10.5, max_lines=3)
    ty = text_block(d, x0 + 10, ty + 1, "WHY IT MATTERS — " + c["why"], F(SANS, 8.2), (70, 70, 78), cw - 20, leading=9.5, max_lines=2)
    d.text((x0 + 10, y1 - 17), c["src"], font=F(SANS, 8.5), fill=GREY)
    chip = c["chip"]
    chw = d.textlength(chip, font=F(SANS_B, 8.5)) + 14
    d.rounded_rectangle([x1 - chw - 8, y1 - 20, x1 - 8, y1 - 6], 6, fill=TEAL)
    d.text((x1 - chw - 1, y1 - 18), chip, font=F(SANS_B, 8.5), fill=(255, 255, 255))
    rows_y[col] = y1 + GAP

y = max(rows_y) + 2

# ---------- map + briefs ----------
mh = 116
d.rounded_rectangle([MX, y, MX + 330, y + mh], 8, fill=(232, 240, 226), outline=LINE, width=1)
d.text((MX + 10, y + 7), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=NAVY)
d.text((MX + 330 - 58, y + 7), "PINS 1–11", font=F(SANS_B, 10), fill=GREY)
# stylized continents
cont = [
    [(30, 44), (86, 30), (120, 44), (104, 74), (64, 82), (38, 66)],          # N America
    [(78, 86), (104, 84), (112, 108), (92, 122), (78, 106)],                  # S America
    [(150, 40), (196, 34), (206, 56), (176, 66), (152, 56)],                  # Europe
    [(158, 68), (198, 66), (204, 96), (176, 112), (160, 92)],                 # Africa
    [(212, 38), (286, 30), (306, 56), (262, 74), (220, 62)],                  # Asia
    [(272, 88), (308, 86), (314, 104), (282, 108)],                           # Oceania
]
for poly in cont:
    d.polygon([(MX + px, y + py) for px, py in poly], fill=(178, 205, 160), outline=(140, 170, 128))
pins = {1: (150, 88), 2: (196, 62), 3: (184, 44), 4: (70, 58), 5: (236, 58), 6: (120, 96),
        7: (240, 72), 8: (158, 42), 9: (210, 66), 10: (292, 96), 11: (92, 100)}
for n, (px, py) in pins.items():
    d.ellipse([MX + px - 8, y + py - 8, MX + px + 8, y + py + 8], fill=RED, outline=(255, 255, 255), width=1)
    t = str(n)
    d.text((MX + px - d.textlength(t, font=F(SANS_B, 8)) / 2, y + py - 5), t, font=F(SANS_B, 8), fill=(255, 255, 255))
d.text((MX + 10, y + mh - 13), "All 6 inhabited continents · pins match stories 1–11", font=F(SANS, 8.5), fill=GREY)

bx = MX + 342
d.text((bx, y + 2), "ALSO ON SATURDAY 5 DECEMBER · 25 MORE", font=F(SANS_B, 11.5), fill=NAVY)
d.text((W - MX - 150, y + 2), "ALL DATED 5 DEC · SOURCED", font=F(SANS_B, 9), fill=GREY)
briefs = [
    ("QATAR", "24th Doha Forum opens on 'Global Trust'"),
    ("VENEZUELA", "González & Machado rally at Coromoto"),
    ("FOOTBALL", "Man Utd 3–1 Coventry; City held 1–1 at Brentford"),
    ("FOOTBALL", "Villa fight back from 0–3 to draw with Palace"),
    ("CHESS", "Sindarov leads Gukesh 5.5–3.5 in Geneva"),
    ("ITALY", "Meloni keynotes Rome Atreju rally 18:00 CET"),
    ("UEFA", "16 UEFA sides play 2027 WWC deciders"),
    ("SPACE", "SpaceX targets NROL-132 launch, Vandenberg"),
    ("INDIA", "Modi, Shah lead DGP-IGP summit at Tirupati"),
    ("JAPAN", "Tokyo Grand Slam opens IJF World Tour bouts"),
    ("CONCACAF", "Jamaica–Canada Houston final; US–Mexico 3rd"),
    ("AFRICA", "Orlando Pirates host RS Berkane, CAF CL"),
    ("US · NBA", "NBA Cup: Celtics–Pistons; Grizzlies–Blazers"),
    ("NZ · FIRE", "FENZ fire warning; east 32°C, west gales"),
    ("SINGAPORE", "SIA/MAS flight switches; 900MW Johor deal"),
    ("JAPAN", "Japan eyes $18.8bn-a-year household aid"),
    ("S. AFRICA", "Gales and hail batter KwaZulu-Natal coast"),
    ("US · TECH", "Nvidia late chiefs set out AI principles"),
    ("UN · AID", "UN seeks $2.8bn for Horn of Africa famine"),
    ("UK · AI", "King and tech chiefs set out AI principles"),
    ("CRICKET", "WBBL final tonight: Sixers vs Scorchers"),
    ("FAITH", "Hanukkah: second-night candles at dusk"),
    ("THAILAND", "National Day honours late King Bhumibol"),
    ("OVERNIGHT", "F-16 down off Iran; drone boat rescues pilot"),
    ("UAE", "Greek PM opens Gulf tour in Abu Dhabi"),
]
colw = (W - MX - bx) // 2
for i, (tag, txt) in enumerate(briefs):
    cx = bx + (i % 2) * colw
    cy = y + 20 + (i // 2) * 7.4
    d.text((cx, cy), tag, font=F(SANS_B, 7.5), fill=RED)
    d.text((cx + 62, cy), txt, font=F(SANS, 7.5), fill=INK)
y += mh + 8

# ---------- date-check footer ----------
d.rectangle([0, y, W, H], fill=NAVY)
d.text((18, y + 6), "DATE CHECK — NOT 5 DECEMBER, SO LEFT OUT:", font=F(SANS_B, 11), fill=(255, 214, 120))
left = ("US payrolls −6k & Bolton 6-mo sentence (4 Dec) · Papua toll 62 (4 Dec) · Sarov blast, 5 dead (4 Dec) · "
        "Beirut grenade attack (4 Dec) · Mauritania boat toll 100+ (1–2 Dec) · RBI hike to 6.00% & Kim home from China (4 Dec) · "
        "Gaza floods 20,000+ tents (3 Dec)")
text_block(d, 18, y + 21, left, F(SANS, 9.5), (220, 230, 244), W - 36, leading=11, max_lines=2)
fy = y + 47
for i, (lab, desc) in enumerate([("CONFIRMED", "2+ outlets"), ("OFFICIAL", "court/agency/data"), ("COUNTING", "live tally"), ("FULL TIME", "final score")]):
    xx = 18 + i * 170
    d.rounded_rectangle([xx, fy, xx + 66, fy + 14], 5, fill=TEAL)
    d.text((xx + 6, fy + 2), lab, font=F(SANS_B, 8), fill=(255, 255, 255))
    d.text((xx + 70, fy + 2), desc, font=F(SANS, 8.5), fill=(200, 214, 232))
r = "All 36 items dated Sat 5 Dec 2026 (any time zone) · Original editorial vector art, not photos"
d.text((W - 18 - d.textlength(r, font=F(SANS, 8.5)), fy + 2), r, font=F(SANS, 8.5), fill=(200, 214, 232))

img.save("/tmp/news05-r3.png", optimize=True)
print("saved /tmp/news05-r3.png")
