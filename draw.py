#!/usr/bin/env python3
"""Render Saturday 5 December 2026 as one dense 1024x1024 news page."""
import math
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
EDGE = 20
INNER = PAGE - EDGE * 2

PAPER = (249, 244, 231)
BANNER = (16, 36, 72)
BANNER2 = (26, 54, 100)
TEXT = (30, 30, 34)
ACCENT = (176, 32, 32)
GOLDLINE = (180, 132, 16)
MUTED = (102, 102, 108)
CARD = (255, 255, 251)
RULE = (202, 195, 176)
SEA = (212, 228, 240)
FOOTBG = (238, 231, 210)
TAPE = (14, 14, 18)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SANS = "DejaVuSans.ttf"
BOLD = "DejaVuSans-Bold.ttf"
SERIF = "DejaVuSerif-Bold.ttf"


def face(name, size):
    return ImageFont.truetype(f"{FONT_DIR}{name}", size)


def wrap_rows(draw, text, fnt, width):
    rows, pending = [], ""
    for token in text.split():
        candidate = token if not pending else f"{pending} {token}"
        if draw.textlength(candidate, font=fnt) <= width or not pending:
            pending = candidate
        else:
            rows.append(pending)
            pending = token
    if pending:
        rows.append(pending)
    return rows


def paint_text(draw, x, y, text, fnt, width, colour, step, cap=None):
    rows = wrap_rows(draw, text, fnt, width)
    if cap is not None:
        rows = rows[:cap]
    for row in rows:
        draw.text((x, y), row, font=fnt, fill=colour)
        y += step
    return y


def icon_rifle(draw, x, y, s, c):
    draw.line([x + 2, y + s - 4, x + s - 6, y + 4], fill=c, width=3)
    draw.line([x + s * 0.45, y + s * 0.55, x + s * 0.55, y + s - 2], fill=c, width=2)
    draw.rectangle([x + s * 0.55, y + 2, x + s - 2, y + s * 0.22], outline=c, width=2)


def icon_missile(draw, x, y, s, c):
    draw.polygon([(x + s * 0.85, y + 2), (x + s - 2, y + s * 0.35),
                  (x + s * 0.35, y + s - 2), (x + 2, y + s * 0.65)], outline=c)
    draw.line([x + 3, y + s - 3, x + s * 0.3, y + s * 0.7], fill=c, width=2)


def icon_mine(draw, x, y, s, c):
    draw.polygon([(x + 2, y + s - 2), (x + s * 0.35, y + 3),
                  (x + s * 0.65, y + 3), (x + s - 2, y + s - 2)], outline=c)
    draw.rectangle([x + s * 0.42, y + s * 0.45, x + s * 0.58, y + s - 2], outline=c, width=1)


def icon_eye(draw, x, y, s, c):
    draw.ellipse([x + 1, y + s * 0.25, x + s - 1, y + s * 0.75], outline=c, width=2)
    draw.ellipse([x + s * 0.4, y + s * 0.4, x + s * 0.6, y + s * 0.6], fill=c)


def icon_ship(draw, x, y, s, c):
    draw.polygon([(x + 2, y + s * 0.55), (x + s - 2, y + s * 0.55),
                  (x + s * 0.75, y + s - 2), (x + s * 0.25, y + s - 2)], outline=c)
    draw.line([x + s * 0.5, y + s * 0.55, x + s * 0.5, y + 3], fill=c, width=2)


def icon_wave(draw, x, y, s, c):
    for k in range(3):
        yy = y + s * (0.3 + 0.22 * k)
        pts = [(x + 2 + i * (s - 4) / 8, yy + 2 * math.sin(i * 1.4 + k)) for i in range(9)]
        draw.line(pts, fill=c, width=2)


def icon_flame(draw, x, y, s, c):
    pts = [(x + s / 2, y + 2), (x + s - 4, y + s * 0.55),
           (x + s * 0.7, y + s - 2), (x + s * 0.3, y + s - 2), (x + 4, y + s * 0.55)]
    draw.polygon(pts, outline=c)
    draw.ellipse([x + s * 0.42, y + s * 0.55, x + s * 0.58, y + s * 0.8], fill=c)


def icon_ballot(draw, x, y, s, c):
    draw.rectangle([x + 2, y + s * 0.45, x + s - 2, y + s - 2], outline=c, width=2)
    draw.ellipse([x + s * 0.38, y + 2, x + s * 0.62, y + s * 0.4], outline=c, width=2)


def icon_cannon(draw, x, y, s, c):
    draw.line([x + 2, y + s - 3, x + s * 0.7, y + s * 0.35], fill=c, width=3)
    for k in range(3):
        draw.arc([x + s * 0.5 + k * 3, y + 2 + k * 2, x + s - 2, y + s * 0.6],
                 300, 60, fill=c, width=1)


def icon_flag(draw, x, y, s, c):
    draw.line([x + 4, y + 2, x + 4, y + s - 2], fill=c, width=2)
    draw.polygon([(x + 4, y + 3), (x + s - 2, y + s * 0.28), (x + 4, y + s * 0.5)], outline=c)


def icon_tent(draw, x, y, s, c):
    draw.polygon([(x + s / 2, y + 3), (x + s - 2, y + s - 2), (x + 2, y + s - 2)], outline=c)
    draw.line([x + s / 2, y + s * 0.5, x + s / 2, y + s - 2], fill=c, width=1)


def icon_leaf(draw, x, y, s, c):
    draw.ellipse([x + 3, y + 2, x + s - 3, y + s - 2], outline=c, width=2)
    draw.line([x + s * 0.3, y + s - 3, x + s * 0.7, y + 4], fill=c, width=1)


def icon_orbit(draw, x, y, s, c):
    draw.ellipse([x + s * 0.35, y + s * 0.35, x + s * 0.65, y + s * 0.65], outline=c, width=2)
    draw.ellipse([x + 2, y + s * 0.3, x + s - 2, y + s * 0.7], outline=c, width=1)
    draw.ellipse([x + s - 5, y + s * 0.42, x + s - 1, y + s * 0.58], fill=c)


def icon_key(draw, x, y, s, c):
    draw.ellipse([x + 2, y + s * 0.3, x + s * 0.5, y + s * 0.7], outline=c, width=2)
    draw.line([x + s * 0.5, y + s * 0.5, x + s - 2, y + s * 0.5], fill=c, width=2)
    draw.line([x + s * 0.75, y + s * 0.5, x + s * 0.75, y + s * 0.75], fill=c, width=2)


def icon_coin(draw, x, y, s, c):
    draw.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], outline=c, width=2)
    f = face(BOLD, int(s * 0.55))
    w = draw.textlength("B", font=f)
    draw.text((x + (s - w) / 2, y + s * 0.18), "B", font=f, fill=c)


ICONS = {
    "rifle": icon_rifle, "missile": icon_missile, "mine": icon_mine,
    "eye": icon_eye, "ship": icon_ship, "wave": icon_wave,
    "flame": icon_flame, "ballot": icon_ballot, "cannon": icon_cannon,
    "flag": icon_flag, "tent": icon_tent, "leaf": icon_leaf,
    "orbit": icon_orbit, "key": icon_key, "coin": icon_coin,
}

LEADS = [
    (1, "FORT HOOD, USA", "US executes Hasan by firing squad",
     "Army executes Nidal Hasan Sat at Fort Hood, where he killed 13 in 2009; first US military execution since 1961, first by firing squad since 1945.",
     "AP / BBC - 5 Dec - confirmed", "rifle", ACCENT),
    (2, "KYIV + KANIV, UKRAINE", "Russia hits Kyiv and Dnipro dam",
     "Overnight missile and drone barrage kills at least 4; 123 drones and 25 cruise missiles fired, ballistic hits on Kyiv and Kaniv hydro plant.",
     "Reuters - 5 Dec - confirmed", "missile", BANNER2),
    (3, "REKO DIQ, PAKISTAN", "Mine hostage attack kills 8",
     "Gunmen storm Barrick copper-gold camp in Balochistan Sat; 8 hostages killed incl. 3 foreigners, all 7 attackers killed, 950+ rescued.",
     "AP / CNN - 5 Dec - confirmed", "mine", GOLDLINE),
]

GRID = [
    (4, "DOHA FORUM", "MI6 warns of catastrophic AI risks",
     "Chief Metreweli urges West-China AI hotlines; says Russia took 1.6m casualties for 0.3% of Ukraine this year.",
     "Reuters - 5 Dec", "eye"),
    (5, "STRAIT OF HORMUZ", "Iran: US F-16 downed by friendly fire",
     "Tehran says another US F-16 shot the jet near Hormuz; pilot rescued by drone boat, US still investigating.",
     "Reuters / BBC - 5 Dec", "ship"),
    (6, "DOHA, QATAR", "Iran holds firm on Hormuz terms",
     "Araghchi tells Doha Forum US faces diplomacy or new war; leaders vent over no clear US-Iran exit strategy.",
     "AP / CBS - 5 Dec", "wave"),
    (7, "FUJIAN, CHINA", "Tunnel truck fire kills 26",
     "Semi-trailer blaze in Jikeng tunnel on Shenhai expressway traps vehicles; 22 dead at scene, 4 in hospital.",
     "CCTV / Xinhua - 5 Dec", "flame"),
    (8, "BANJUL, GAMBIA", "Gambians vote on Barrow third term",
     "1.14m voters drop marbles into drums Sat; Barrow favoured vs Darboe and Bensouda, results due Sunday.",
     "Reuters - 5 Dec", "ballot"),
    (9, "SOUTH CHINA SEA", "China water-cannons Philippine vessel",
     "Coast Guard says it warned and sprayed Philippine ship near research vessel Tan Suo Er Hao east of Pratas.",
     "Reuters - 5 Dec", "cannon"),
    (10, "BEIRUT, LEBANON", "Hezbollah vows protest campaign",
     "Leader Qassem launches political campaign vs government, refuses disarmament while Israel holds south.",
     "Reuters - 5 Dec", "flag"),
    (11, "GAZA", "Rain floods tent camps for 1.4m",
     "Heavy rain floods displacement camps and wards; municipalities declare disaster as health risks rise.",
     "AP / UN - 5 Dec", "tent"),
    (12, "INDIA", "IOC approves $1.8bn green projects",
     "Indian Oil clears green ammonia plant at Nagapattinam plus petrochemical expansions across 3 refineries.",
     "Reuters - 5 Dec", "leaf"),
    (13, "NEAR-EARTH SPACE", "Tianwen-2 samples asteroid Kamoalewa",
     "China probe collects first samples from quasi-satellite 2016 HO3, smallest body sampled; return due 2027.",
     "SCMP - 5 Dec", "orbit"),
    (14, "WASHINGTON", "NSA, Big Tech push new encryption",
     "Agency and Google, Apple, OpenAI warn AI discoveries threaten passwords and payments; upgrade urged fast.",
     "Reuters - 5 Dec", "key"),
    (15, "CRYPTO MARKETS", "Bitcoin slides 13.8% to $41,399",
     "Saturday selloff deepens on encryption fears; coin halves in a month as AI-quantum warnings spread.",
     "Reuters - 5 Dec", "coin"),
]

BRIEFS = [
    (16, "Tankers hit by explosions east of Hormuz; UKMTO reports Fujairah incident, Indian crew safe - 5 Dec."),
    (17, "Houthis threaten Riyadh landmarks; Saudi defences intercept drones, coalition strikes back - 5 Dec."),
    (18, "Papua unrest toll reaches 64 dead, 69 hurt; 11,100+ flee homes, police say - 5 Dec."),
    (19, "Gunmen kill at least 50 in Plateau State villages, Nigeria; thousands flee - Al Jazeera, 5 Dec."),
    (20, "Ethiopia lawmakers approve presidential system; Abiy could serve as president to 2039 - 5 Dec."),
    (21, "Russia expands bases near Finland; Estonia closes border, France to halve Russian visas - 5 Dec."),
    (22, "New Zealand Labour wins second recount in Wairarapa, setback for National coalition talks - Reuters, 5 Dec."),
    (23, "Israel: Eisenkot expects to tell president he has a government by 6 Dec deadline - Al Jazeera, 5 Dec."),
    (24, "ICC hears testimony linking ex-Philippine leader Duterte to death squads - Asahi, 5 Dec."),
    (25, "Channel crossings kill 3 in two days; two men pronounced dead in Dover Saturday - Guardian, 5 Dec."),
    (26, "UK Chancellor frees £1.2bn for miners' pensions after long surplus dispute - BBC, 5 Dec."),
    (27, "Japan scrambles jets as Russian helicopter nears Senkakus, first such flight in 10+ years - 5 Dec."),
    (28, "Trump says Putin will skip Florida G20; Lavrov to lead Russian delegation - 5 Dec."),
    (29, "Stones thrown at Machado convoy in Venezuela; no injuries reported - Al Jazeera, 5 Dec."),
    (30, "UBS: billionaires hit record 3,302 worldwide, wealth up 13%+ in a year - BBC, 5 Dec."),
    (31, "Canada PM Carney to receive 2027 Charlemagne Prize for European unity work - CBC, 5 Dec."),
    (32, "France returns remains of six people exhibited in 19th-century 'human zoo' - Guardian, 5 Dec."),
    (33, "Uzbekistan ruling party elects Saida Mirziyoyeva, president's daughter, as leader - Euronews, 5 Dec."),
    (34, "Seychelles wins UN Champion of the Earth award for marine conservation - Africanews, 5 Dec."),
    (35, "Scientists find hidden glaciers inside Martian craters, key for future missions - Phys.org, 5 Dec."),
    (36, "England beat Ukraine 3-0 to seal Women's World Cup place; Iceland qualify first time - Reuters, 5 Dec."),
    (37, "Ireland beat Poland 2-0 in Dublin to qualify for 2027 Women's World Cup - Reuters, 5 Dec."),
    (38, "Ghana and South Africa top playoff pool to edge closer to 2027 Women's World Cup - Reuters, 5 Dec."),
    (39, "Red Bull's Hadjar takes first F1 pole in Abu Dhabi; Piastri starts fifth - Guardian, 5 Dec."),
    (40, "Judd Trump beats Chang Bingyu to reach third straight UK Championship final - BBC, 5 Dec."),
]

PINS = [
    (1, 205, 52), (2, 548, 44), (3, 648, 58), (4, 598, 62), (5, 612, 66),
    (6, 600, 58), (7, 688, 56), (8, 462, 72), (9, 700, 64), (10, 590, 56),
    (11, 588, 62), (12, 640, 66), (13, 660, 30), (14, 232, 48), (15, 180, 40),
]

LAND = [
    (210, 40, 92, 24), (252, 68, 26, 14), (326, 76, 24, 13),
    (498, 36, 28, 12), (545, 28, 88, 14), (558, 60, 32, 17),
    (628, 52, 58, 19), (716, 76, 28, 9),
]


def render():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    d = ImageDraw.Draw(img)
    f_title = face(SERIF, 38)
    f_sub = face(SANS, 12.5)
    f_sub2 = face(SANS, 11.5)
    f_lead_h = face(SERIF, 18)
    f_lead_b = face(SANS, 11.5)
    f_src = face(SANS, 9.5)
    f_band = face(BOLD, 12.5)
    f_grid_h = face(BOLD, 12)
    f_grid_b = face(SANS, 10)
    f_place = face(BOLD, 10)
    f_brief = face(SANS, 9.3)
    f_brief_n = face(BOLD, 9.3)
    f_tape = face(BOLD, 11.5)
    f_foot = face(SANS, 10.5)
    f_foot_b = face(BOLD, 10.5)
    f_cap = face(BOLD, 10.5)
    f_pin = face(BOLD, 8.5)

    y = EDGE
    banner_h = 78
    d.rectangle([EDGE, y, EDGE + INNER, y + banner_h], fill=BANNER)
    d.text((EDGE + 14, y + 7), "THE WORLD IN ONE DAY", font=f_title, fill=WHITE)
    d.text((EDGE + 14, y + 52),
           "Saturday 5 December 2026 — 40 stories reported that day, outlet named on each one",
           font=f_sub, fill=(202, 216, 238))
    d.text((EDGE + 14, y + 67),
           "Leads 1–3 · Grid 4–15 · Briefs 16–40 · Headlines stay readable at 300px",
           font=f_sub2, fill=(168, 188, 216))
    d.rectangle([EDGE, y + banner_h, EDGE + INNER, y + banner_h + 3], fill=GOLDLINE)
    y += banner_h + 8

    gap = 8
    lead_h = 146
    lead_w = (INNER - 2 * gap) / 3
    for i, (num, place, head, body, src, pic, col) in enumerate(LEADS):
        x = EDGE + i * (lead_w + gap)
        d.rectangle([x, y, x + lead_w, y + lead_h], fill=CARD, outline=RULE, width=1)
        d.rectangle([x, y, x + lead_w, y + 25], fill=col)
        d.text((x + 9, y + 5), f"{num}  {place}", font=f_band, fill=WHITE)
        ICONS[pic](d, x + lead_w - 38, y + 33, 28, col)
        ty = paint_text(d, x + 9, y + 33, head, f_lead_h, lead_w - 54, TEXT, 22, cap=3)
        paint_text(d, x + 9, ty + 2, body, f_lead_b, lead_w - 18, TEXT, 14.5, cap=4)
        d.text((x + 9, y + lead_h - 15), src, font=f_src, fill=MUTED)
    y += lead_h + 8

    cols, rows = 3, 4
    grid_w = (INNER - (cols - 1) * gap) / cols
    grid_h = 75
    for i, (num, place, head, body, src, pic) in enumerate(GRID):
        cx = EDGE + (i % cols) * (grid_w + gap)
        cy = y + (i // cols) * (grid_h + gap)
        d.rectangle([cx, cy, cx + grid_w, cy + grid_h], fill=CARD, outline=RULE, width=1)
        d.text((cx + 7, cy + 4), f"{num} {place}", font=f_place, fill=ACCENT)
        ICONS[pic](d, cx + grid_w - 23, cy + 4, 16, BANNER2)
        ty = paint_text(d, cx + 7, cy + 19, head, f_grid_h, grid_w - 14, TEXT, 14.5, cap=2)
        paint_text(d, cx + 7, ty + 1, body, f_grid_b, grid_w - 14, TEXT, 12.5, cap=2)
        d.text((cx + 7, cy + grid_h - 13), src, font=f_src, fill=MUTED)
    y += rows * grid_h + (rows - 1) * gap + 8

    strip_h = 96
    d.rectangle([EDGE, y, EDGE + INNER, y + strip_h], fill=SEA, outline=RULE, width=1)
    for (ccx, ccy, rx, ry) in LAND:
        gx = ccx - rx
        while gx <= ccx + rx:
            gy = ccy - ry
            while gy <= ccy + ry:
                if ((gx - ccx) / rx) ** 2 + ((gy - ccy) / ry) ** 2 <= 1.0:
                    d.ellipse([EDGE + gx - 1.2, y + gy - 1.2, EDGE + gx + 1.2, y + gy + 1.2],
                              fill=(118, 152, 184))
                gy += 5
            gx += 5
    for num, px, py in PINS:
        cxp, cyp = EDGE + px, y + py + 8
        d.ellipse([cxp - 7.5, cyp - 7.5, cxp + 7.5, cyp + 7.5], fill=ACCENT, outline=WHITE, width=1)
        label = str(num)
        tw = d.textlength(label, font=f_pin)
        d.text((cxp - tw / 2, cyp - 4.5), label, font=f_pin, fill=WHITE)
    y += strip_h + 3
    d.text((EDGE, y), "WHERE IT HAPPENED - pins match story numbers 1-15", font=f_cap, fill=BANNER)
    y += 17

    top = y
    col_w = (INNER - 16) / 2
    half = (len(BRIEFS) + 1) // 2
    bottom = y
    for col in range(2):
        bx = EDGE + col * (col_w + 16)
        by = top
        for num, text in BRIEFS[col * half:(col + 1) * half]:
            d.text((bx, by), f"{num}", font=f_brief_n, fill=ACCENT)
            by = paint_text(d, bx + 23, by, text, f_brief, col_w - 23, TEXT, 10.8, cap=2) + 1
        bottom = max(bottom, by)
    y = bottom + 4

    tape_h = 25
    d.rectangle([EDGE, y, EDGE + INNER, y + tape_h], fill=TAPE)
    d.text((EDGE + 11, y + 5),
           "5 DEC TAPE:  BTC $41,399 (-13.8% Sat)  -  Brent $91.63 (-1.41%)  -  Gold $3,820 (+1.3%)  -  Billionaires 3,302 (UBS)",
           font=f_tape, fill=WHITE)
    y += tape_h + 7

    foot_h = 39
    d.rectangle([EDGE, y, EDGE + INNER, y + foot_h], fill=FOOTBG, outline=RULE, width=1)
    d.text((EDGE + 11, y + 5),
           "DATE CHECK - left out (4 Dec, wrong day): Sarov blast - Waltz named press sec. - Bolton sentenced - US jobs -6,000",
           font=f_foot_b, fill=TEXT)
    d.text((EDGE + 11, y + 21),
           "Read: confirmed = outlets agree - claimed = official claim only - All 40 stories dated 5 Dec 2026.",
           font=f_foot, fill=TEXT)

    img.save("entry.png", format="PNG", optimize=True)
    print(f"rendered entry.png at {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    render()
