#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261126, account b135, layout V131.
V131: masthead + DATE CHECK strip; hero pair Hormuz+Tarif on top; Macy's as a
full-width banner in the middle; cards 5x2; map left + ALSO right at bottom;
timeline strip + footer. All art is drawn on small per-box layers and pasted,
so art can never leave its box. All text is measured with PIL and asserted.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(sz, bold=False):
    return ImageFont.truetype(FB if bold else FD, sz)


def tw(draw, s, font):
    return draw.textlength(s, font=font)


def wrap(draw, s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


# --- registries for asserts -------------------------------------------------
TEXTBOXES = []   # (x0,y0,x1,y1,parent,label)
ARTBOXES = []    # (x0,y0,x1,y1,label)
DOT_RED = (198, 32, 32)


def reg_text(x0, y0, x1, y1, parent, label):
    TEXTBOXES.append((x0, y0, x1, y1, parent, label))
    assert x0 >= parent[0] - 0.5 and y0 >= parent[1] - 0.5, \
        "text %s escapes parent top/left" % label
    assert x1 <= parent[2] + 0.5 and y1 <= parent[3] + 0.5, \
        "text %s escapes parent bottom/right: %s vs %s" % (label, (x1, y1), parent)


def reg_art(box, label):
    ARTBOXES.append((box[0], box[1], box[2], box[3], label))


def draw_lines(draw, x, y, lines, font, fill, lh, parent, label):
    """Draw wrapped lines, register each line bbox, return bottom y."""
    for i, ln in enumerate(lines):
        yy = y + i * lh
        w = draw.textlength(ln, font=font)
        draw.text((x, yy), ln, font=font, fill=fill)
        reg_text(x, yy, x + w, yy + font.size, parent, "%s L%d" % (label, i))
    return y + len(lines) * lh


# --- content ----------------------------------------------------------------
DATE_L1 = ("OUT: COP31 fails (22 Nov)  \u00b7  Shenzhou-24 launch (25 Nov)  \u00b7  "
           "Cairo tanker, 31 dead (25 Nov)  \u00b7  Cartagena hostages freed (25 Nov)")
DATE_L2 = ("OUT: Australia\u2013Solomon pact (25 Nov)  \u00b7  UK energy +26% (25 Nov)  "
           "\u00b7  Huawei convicted (24 Nov)")

HEROES = [
    dict(key="H2", tag="[CL]", place="STRAIT OF HORMUZ",
         head="IRGC claims two tankers hit by mines",
         deck=("One supertanker carried over 2 million barrels of crude near "
               "Khasab, Oman; the claim is unverified."),
         why=("WHY IT MATTERS: A widening Iran war at the world's oil "
              "chokepoint; Brent rose to $93.8 a barrel."),
         stat="2M BARRELS  \u00b7  BRENT $93.8 (+0.9%)"),
    dict(key="H3", tag="[C]", place="TRADE",
         head="Trump tariffs: markets rebound worldwide",
         deck=("Europe and Asia rise as the new duties will not stack on "
               "July's tariffs; Wall Street shut for Thanksgiving."),
         why=("WHY IT MATTERS: The feared global trade shock looks milder "
              "than feared; hearings are set for 25 Jan."),
         stat="14 PARTNERS  \u00b7  CHINA 20%  \u00b7  STOXX +1.6%"),
]
MACY = dict(key="H1", tag="[C]", place="NEW YORK",
            head="Macy's 100th Thanksgiving parade postponed \u2014 a first for weather",
            deck=("A major East Coast storm grounds the giant balloons; high wind "
                  "warning from 10:00 Thursday, gusts to 60 mph."),
            why=("WHY IT MATTERS: America's most iconic Thanksgiving parade moves "
                 "to Saturday; balloon rules face a rethink."),
            stat="100TH EDITION  \u00b7  FIRST WEATHER POSTPONEMENT  \u00b7  SAT 28 NOV 08:30 ET")

CARDS = [
    ("01", "GAZA", "[C]", "Israel kills Hamas education chief",
     "Abu Nada and his wife die in a Deir al-Balah strike; 9 killed.",
     "9 KILLED \u00b7 3RD NIGHT OF STRIKES"),
    ("02", "KYIV", "[C]", "Russian ballistic strike hits Kyiv mall",
     "Missiles and 113 drones hit overnight; 7 wounded in Desnianskyi.",
     "7 HURT \u00b7 113 DRONES"),
    ("03", "BOGOR", "[C]", "Flooded illegal gold mine in Bogor",
     "Rescuers search 100 m underground after heavy rain; toll rises.",
     "13 DEAD \u00b7 13 MISSING"),
    ("04", "JERUSALEM", "[C]", "Judge urges bribery charge dropped",
     "Judge urges prosecutors to drop Case 4000, the sole bribery count.",
     "CASE 4000 \u00b7 SOLE BRIBERY COUNT"),
    ("05", "PYONGYANG", "[C]", "Kim tours nuclear plant, urges tactical nukes",
     "Kim urges wider tactical nuclear use, state media say.",
     "TACTICAL NUCLEAR PUSH"),
    ("06", "WASHINGTON", "[C]", "FCC clears 1M SpaceX satellites",
     "First US approval for orbital data centres; 1 million modules.",
     "1M MODULES \u00b7 APPROVED 25 NOV"),
    ("07", "LONDON", "[C]", "UK net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, year to June 2026.",
     "77,000 \u00b7 LOWEST SINCE 1997"),
    ("08", "MOSCOW", "[C]", "Russia approves record military budget",
     "Record defence spending signed off as the war grinds on.",
     "RECORD POST-SOVIET BUDGET"),
    ("09", "BANGKOK", "[C]", "Blast at Bangkok oil depot hurts 7",
     "Explosion triggers evacuation warnings; fire out in ~30 minutes.",
     "7 HURT \u00b7 FIRE OUT IN ~30 MIN"),
    ("10", "COLOGNE", "[C]", "2 held over German synagogue plot",
     "Iraqi suspects held in Cologne and Heidelberg over a March plot.",
     "2 HELD \u00b7 COLOGNE + HEIDELBERG"),
]

ALSO = [
    "Eisenkot seals first Israel coalition deal [C]",
    "Merz warns Russia's ambitions go beyond Ukraine [C]",
    "UK on alert over drone threat to air bases [R]",
    "Norse Atlantic suspends all flights, warns of bankruptcy [C]",
    "Poundland enters administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky to Moscow; he declines [C]",
    "Kushner calls Putin \"grandmaster of politics\" [C]",
    "Estonia decides to close its border [C]",
    "Copernicus confirms longest stretch above 2\u00b0C warming [C]",
    "Nvidia halts AI server shipments to four countries [R]",
    "US Bitcoin funds hit a record $4.94bn [C]",
    "UN rights chief warns of Gaza atrocity crimes risk [C]",
    "Couple aged 37 and 38 killed in Kharkiv apartment strike [C]",
    "18 wounded in Kryvyi Rih strike [C]",
    "Ukraine hits Savasleyka air base; 5 aircraft damaged [C]",
    "Subkhankulovo pump station in Bashkortostan ablaze [C]",
    "Cargo ship near Odesa reportedly hit [R]",
    "Russia claims drone sites hit in Kyiv strike [R]",
    "UKMTO: blast 50 nm west of Dubai, crew safe [C]",
    "Saudi defences down 2 missiles to Riyadh, 25 Nov [CL]",
    "Houthi claim strike on Ras Tanura refinery, 25 Nov [CL]",
    "Philadelphia Thanksgiving parade cancelled in bad weather [C]",
    "Mayor Mamdani to miss Saturday parade after foot surgery [C]",
    "OPEC+ meets 29 Nov on 2027 output [C]",
    "Nvidia down 3.91% to $149.30 [C]",
    "Steelers release Aaron Rodgers, 25 Nov [CL]",
    "Musk pledges 2 SpaceX shares per child [C]",
    "Ebola in Congo: 12,021 cases, 5,904 dead [C]",
    "Andy Taylor dies aged 65, 25 Nov [CL]",
    "Bears beat Lions 39-35 on Thanksgiving [C]",
    "Eagles edge Cowboys 39-38 [C]",
    "Bills beat Chiefs 13-10 [C]",
    "S&P warns Nvidia board may be compromised [R]",
    "Gold $3,572 an ounce, down 0.2% on Thursday [C]",
    "Dollar flat at 103.71 [C]",
]
assert len(ALSO) == 37, len(ALSO)
for _it in ALSO:
    assert ("[C]" in _it) or ("[R]" in _it) or ("[CL]" in _it), "ALSO missing tag: %s" % _it
    if "25 Nov" in _it:
        assert "[CL]" in _it, "25 Nov ALSO item must be [CL]: %s" % _it
assert sum(1 for _it in ALSO if "Ras Tanura" in _it) <= 1
assert sum(1 for _it in ALSO if "Philadelphia" in _it) <= 1
assert "Bangchak" not in " ".join(ALSO + [c[3] for c in CARDS] + [c[4] for c in CARDS])
assert "third senior Hamas official" not in " ".join(ALSO).lower()

TIMELINE = [
    ("OVERNIGHT", "Kyiv mall hit"),
    ("10:00 ET", "Wind warning"),
    ("MORNING", "Parade delayed"),
    ("MIDDAY", "Markets rebound"),
    ("AFTERNOON", "Hormuz claim"),
    ("EVENING", "Gaza toll: 9 dead"),
]
for _t, _l in TIMELINE:
    assert len(_t + " " + _l) <= 28, (_t, _l)

# map pins: (num, name, lon, lat, label dx, dy, dot dx, dy)
PINS = [
    (1, "NEW YORK", -74.0, 40.7, -70, 12, -8, -4),
    (2, "WASHINGTON", -77.0, 38.9, 12, 12, -12, 11),
    (3, "LONDON", -0.1, 51.5, -68, -44, 0, 0),
    (4, "COLOGNE", 7.0, 50.9, -88, -25, 12, -8),
    (5, "KYIV", 30.5, 50.4, -107, -26, 4, 4),
    (6, "MOSCOW", 37.6, 55.7, -119, 2, 8, -6),
    (7, "GAZA", 34.5, 31.5, -107, -12, -2, 1),
    (8, "HORMUZ", 56.5, 26.5, 10, -20, 0, 0),
    (9, "BANGKOK", 100.5, 13.7, -16, -20, -3, 2),
    (10, "BOGOR", 106.8, -6.6, -12, 12, 0, 0),
]

LAND = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-75, 72),
     (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 9), (-72, 12), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -45), (-70, -54), (-73, -37), (-70, -20), (-77, -12), (-80, -3)],
    # Rusia barat (revisi #2 b135): poligon terpisah yang memperpanjang daratan
    # Eropa ke timur sampai lon 55, digambar SEBELUM poligon Eropa supaya
    # fill Eropa menutup garis outline-nya di daerah tumpang-tindih (lon 26-30).
    # Menutup celah laut antara Eropa (terpotong di lon 30) dan Asia: dot 5
    # KYIV (lon 30,5) + dot 6 MOSCOW (lon 37,6) kini di atas daratan pada
    # posisi geografis benar mereka, tanpa menggeser dot/label apa pun.
    # Batas dipilih longgar dari kedua dot (r=6): utara lat 67-68, timur
    # lon 55, selatan lat 41-42, barat lon 26 (menutup sisi barat dot 5).
    [(26, 56), (28, 60), (36, 64), (44, 67), (52, 68), (55, 64), (55, 56),
     (52, 50), (48, 45), (42, 42), (35, 41), (30, 42), (27, 42), (26, 46)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (24, 58), (30, 60), (30, 70), (25, 71), (18, 69), (12, 65), (5, 60),
     (-5, 58), (-10, 54), (-10, 43)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -18), (32, -29), (26, -34),
     (20, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8)],
    [(30, 36), (36, 36), (44, 39), (48, 30), (56, 26), (58, 25), (66, 25), (72, 20),
     (80, 8), (77, 8), (80, 13), (90, 22), (92, 16), (98, 10), (100, 8), (104, 2),
     (108, -5), (106, -6), (114, -22), (120, -34), (130, -12), (135, -15),
     (140, -38), (150, -39), (142, -11), (140, 35), (135, 34), (130, 33), (127, 40),
     (130, 42), (135, 44), (140, 45), (142, 50), (158, 52), (162, 60), (170, 66),
     (178, 65), (170, 60), (158, 55), (150, 59), (142, 55), (140, 50), (135, 43),
     (130, 38), (127, 35), (122, 39), (120, 32), (115, 23), (110, 20), (108, 18),
     (105, 10), (103, 1), (100, 7), (97, 16), (92, 21), (89, 22), (86, 20),
     (80, 15), (75, 10), (72, 20), (66, 25), (60, 25), (57, 27), (52, 28),
     (50, 29), (48, 30), (44, 29), (40, 31), (36, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -27), (153, -24),
     (146, -19), (142, -11), (135, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
]


# --- art layers (each confined to its own box) --------------------------------
def art_balloons(w, h):
    im = Image.new("RGB", (w, h), (38, 68, 110))
    d = ImageDraw.Draw(im)
    d.rectangle([0, h - 26, w, h], fill=(52, 58, 64))
    for cx, cy, r, col in [(52, 42, 26, (214, 48, 49)), (118, 34, 30, (43, 108, 196)),
                           (182, 46, 24, (232, 180, 40))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(255, 255, 255), width=2)
        d.line([cx, cy + r, cx - 8, h - 26], fill=(230, 230, 230), width=1)
        d.line([cx, cy + r, cx + 8, h - 26], fill=(230, 230, 230), width=1)
    f = F(15, True)
    t = "100TH"
    d.text((10, 10), t, font=f, fill=(255, 255, 255),
           stroke_width=2, stroke_fill=(20, 30, 60))
    # (g) label fully inside art box: 10<=x, 10+~11<=h, width ~62<=w
    assert 10 + d.textlength(t, font=f) <= w and 10 + f.size <= h
    return im


def art_tanker(w, h):
    im = Image.new("RGB", (w, h), (16, 42, 68))
    d = ImageDraw.Draw(im)
    d.rectangle([0, h - 30, w, h], fill=(18, 60, 90))
    # hull + superstructure, all inside box
    d.polygon([(8, h - 34), (w - 8, h - 34), (w - 22, h - 14), (18, h - 14)], fill=(30, 30, 34))
    d.rectangle([w - 58, h - 52, w - 30, h - 34], fill=(200, 200, 200))
    # flames above hull, below top edge
    for cx, fh, col in [(30, 26, (255, 170, 0)), (52, 34, (255, 110, 0)), (76, 24, (255, 200, 60))]:
        d.polygon([(cx - 9, h - 34), (cx, h - 34 - fh), (cx + 9, h - 34)], fill=col)
    d.ellipse([w - 96, 10, w - 82, 24], fill=(90, 90, 90))  # mine
    d.line([w - 89, 24, w - 89, 34], fill=(200, 200, 200), width=1)
    return im


def art_chart(w, h):
    im = Image.new("RGB", (w, h), (12, 60, 44))
    d = ImageDraw.Draw(im)
    vals = [30, 44, 38, 58, 52, 72, 66, 88]
    bw = w // len(vals)
    for i, v in enumerate(vals):
        x0 = i * bw + 4
        bh = int(v / 100.0 * (h - 22))
        d.rectangle([x0, h - 8 - bh, x0 + bw - 8, h - 8], fill=(46, 180, 110))
    pts = [(i * bw + bw // 2, h - 8 - int(v / 100.0 * (h - 22))) for i, v in enumerate(vals)]
    d.line(pts, fill=(255, 220, 80), width=3)
    for x, y in pts:
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 220, 80))
    return im


def hero_pair_panel(img, d, panel, hero, artfn, navy, ink, red, blue):
    """Hero panel with art at top-right; text column on the left, WHY + stat
    full-width below the art. Art bbox and every text bbox are disjoint."""
    x0, y0, x1, y1 = panel
    d.rectangle(panel, fill=(255, 255, 255), outline=(180, 180, 180), width=1)
    d.rectangle([x0, y0, x1, y0 + 3], fill=navy)
    art = (x1 - 152, y0 + 30, x1 - 10, y0 + 126)
    reg_art(art, hero["key"] + " art")
    img.paste(artfn(art[2] - art[0], art[3] - art[1]), (art[0], art[1]))
    txw = (art[0] - 12) - (x0 + 12)
    fh = F(11, True)
    kick = "%s \u00b7 %s" % (hero["key"], hero["place"])
    d.text((x0 + 12, y0 + 8), kick, font=fh, fill=navy)
    reg_text(x0 + 12, y0 + 8, x0 + 12 + d.textlength(kick, font=fh), y0 + 8 + fh.size,
             panel, hero["key"] + " kicker")
    tagw = d.textlength(hero["tag"], font=fh)
    tagx = x1 - 12 - tagw
    assert tagx > x0 + 12 + d.textlength(kick, font=fh) + 8, "hero tag hits kicker"
    d.text((tagx, y0 + 8), hero["tag"], font=fh, fill=red if hero["tag"] == "[CL]" else (0, 110, 60))
    reg_text(tagx, y0 + 8, tagx + tagw, y0 + 8 + fh.size, panel, hero["key"] + " tag")
    fhd = F(17, True)
    hl = wrap(d, hero["head"], fhd, txw)
    assert len(hl) <= 2, "hero headline wraps to %d lines" % len(hl)
    bottom = draw_lines(d, x0 + 12, y0 + 28, hl, fhd, ink, 20, panel, hero["key"] + " head")
    assert bottom <= art[3], "hero headline reaches art bottom"
    fdk = F(11)
    dl = wrap(d, hero["deck"], fdk, txw)
    assert len(dl) <= 3, "hero deck wraps to %d lines" % len(dl)
    bottom = draw_lines(d, x0 + 12, bottom + 4, dl, fdk, (60, 60, 60), 14, panel,
                        hero["key"] + " deck")
    assert bottom <= y0 + 132, "hero deck overflows into WHY"
    why = (x0 + 8, y0 + 136, x1 - 8, y0 + 170)
    d.rectangle(why, fill=(232, 240, 252))
    fw = F(10)
    wl = wrap(d, hero["why"], fw, why[2] - why[0] - 12)
    assert len(wl) <= 2, "hero WHY wraps to %d lines" % len(wl)
    wb = draw_lines(d, why[0] + 6, why[1] + 4, wl, fw, navy, 13, why, hero["key"] + " WHY")
    assert wb <= why[3], "hero WHY overflows its box"
    fs = F(11, True)
    assert d.textlength(hero["stat"], font=fs) <= x1 - x0 - 24, "hero stat too wide"
    d.text((x0 + 12, y0 + 176), hero["stat"], font=fs, fill=blue)
    reg_text(x0 + 12, y0 + 176, x0 + 12 + d.textlength(hero["stat"], font=fs),
             y0 + 176 + fs.size, panel, hero["key"] + " stat")


def macy_banner(img, d, panel, navy, ink, red, blue):
    x0, y0, x1, y1 = panel
    d.rectangle(panel, fill=(255, 255, 255), outline=(180, 180, 180), width=1)
    d.rectangle([x0, y0, x1, y0 + 3], fill=(150, 30, 30))
    art = (x0 + 10, y0 + 10, x0 + 230, y0 + 118)
    reg_art(art, "H1 art")
    img.paste(art_balloons(art[2] - art[0], art[3] - art[1]), (art[0], art[1]))
    tx = art[2] + 14
    fh = F(11, True)
    kick = "HERO 1 \u00b7 NEW YORK"
    d.text((tx, y0 + 8), kick, font=fh, fill=navy)
    reg_text(tx, y0 + 8, tx + d.textlength(kick, font=fh), y0 + 8 + fh.size, panel, "H1 kicker")
    tagw = d.textlength("[C]", font=fh)
    tagx = x1 - 12 - tagw
    assert tagx > tx + d.textlength(kick, font=fh) + 8
    d.text((tagx, y0 + 8), "[C]", font=fh, fill=(0, 110, 60))
    reg_text(tagx, y0 + 8, tagx + tagw, y0 + 8 + fh.size, panel, "H1 tag")
    fhd = F(18, True)
    hl = wrap(d, MACY["head"], fhd, x1 - 12 - tx)
    assert len(hl) <= 2, "H1 headline wraps to %d lines" % len(hl)
    bottom = draw_lines(d, tx, y0 + 28, hl, fhd, ink, 21, panel, "H1 head")
    fdk = F(11)
    dl = wrap(d, MACY["deck"], fdk, x1 - 12 - tx)
    assert len(dl) <= 2, "H1 deck wraps to %d lines" % len(dl)
    bottom = draw_lines(d, tx, bottom + 3, dl, fdk, (60, 60, 60), 14, panel, "H1 deck")
    fw = F(10)
    wl = wrap(d, MACY["why"], fw, x1 - 12 - tx)
    assert len(wl) <= 2, "H1 WHY wraps to %d lines" % len(wl)
    wb = draw_lines(d, tx, bottom + 2, wl, fw, navy, 13, panel, "H1 WHY")
    assert wb <= y1 - 21, "H1 WHY overflows into stat"
    fs = F(11, True)
    assert d.textlength(MACY["stat"], font=fs) <= x1 - 12 - tx, "H1 stat too wide"
    d.text((tx, y1 - 19), MACY["stat"], font=fs, fill=blue)
    reg_text(tx, y1 - 19, tx + d.textlength(MACY["stat"], font=fs), y1 - 19 + fs.size,
             panel, "H1 stat")


def cards_grid(d, navy, ink, red):
    for i, (num, place, tag, head, deck, stat) in enumerate(CARDS):
        cx = 8 + (i % 5) * 204
        cy = 432 + (i // 5) * 96
        panel = (cx, cy, cx + 196, cy + 92)
        d.rectangle(panel, fill=(255, 255, 255), outline=(180, 180, 180), width=1)
        fh = F(10, True)
        kick = "%s %s" % (num, place)
        d.text((cx + 8, cy + 6), kick, font=fh, fill=navy)
        reg_text(cx + 8, cy + 6, cx + 8 + d.textlength(kick, font=fh), cy + 6 + fh.size,
                 panel, "card %s kicker" % num)
        tagw = d.textlength(tag, font=fh)
        tagx = cx + 196 - 8 - tagw
        assert tagx > cx + 8 + d.textlength(kick, font=fh) + 6, "card tag hits kicker"
        d.text((tagx, cy + 6), tag, font=fh, fill=(0, 110, 60))
        reg_text(tagx, cy + 6, tagx + tagw, cy + 6 + fh.size, panel, "card %s tag" % num)
        fhd = F(11, True)
        hl = wrap(d, head, fhd, 180)
        assert len(hl) <= 2, "card %s headline %d lines" % (num, len(hl))
        bottom = draw_lines(d, cx + 8, cy + 22, hl, fhd, ink, 13, panel, "card %s head" % num)
        fdk = F(9)
        dl = wrap(d, deck, fdk, 180)
        assert len(dl) <= 2, "card %s deck %d lines" % (num, len(dl))
        bottom = draw_lines(d, cx + 8, bottom + 2, dl, fdk, (60, 60, 60), 11, panel,
                            "card %s deck" % num)
        assert bottom <= cy + 76, "card %s deck overflows stat" % num
        fs = F(9, True)
        assert d.textlength(stat, font=fs) <= 180, "card %s stat too wide" % num
        d.text((cx + 8, cy + 78), stat, font=fs, fill=(150, 30, 30))
        reg_text(cx + 8, cy + 78, cx + 8 + d.textlength(stat, font=fs), cy + 78 + fs.size,
                 panel, "card %s stat" % num)


def map_panel(img, d, panel, navy):
    x0, y0, x1, y1 = panel
    d.rectangle(panel, fill=(255, 255, 255), outline=(180, 180, 180), width=1)
    fh = F(11, True)
    ht = "WORLD MAP \u2014 WHERE IT HAPPENED"
    d.text((x0 + 10, y0 + 7), ht, font=fh, fill=navy)
    reg_text(x0 + 10, y0 + 7, x0 + 10 + d.textlength(ht, font=fh), y0 + 7 + fh.size,
             panel, "map header")
    mx0, my0, mx1, my1 = x0 + 6, y0 + 28, x1 - 6, y0 + 252
    mw, mh = mx1 - mx0, my1 - my0
    # land on its own layer, clipped to the map rect by construction
    layer = Image.new("RGB", (mw, mh), (214, 232, 244))
    ld = ImageDraw.Draw(layer)

    def proj(lon, lat):
        return ((lon + 180.0) / 360.0 * mw, (90.0 - lat) / 180.0 * mh)

    for poly in LAND:
        ld.polygon([proj(lo, la) for lo, la in poly], fill=(196, 208, 178),
                   outline=(150, 165, 135))
    img.paste(layer, (mx0, my0))
    d.rectangle([mx0, my0, mx1, my1], outline=(160, 160, 160), width=1)
    fl = F(9, True)
    dots, labels = [], []
    for num, name, lon, lat, ldx, ldy, ddx, ddy in PINS:
        px, py = proj(lon, lat)
        dx, dy = mx0 + px + ddx, my0 + py + ddy
        assert mx0 + 8 <= dx <= mx1 - 8 and my0 + 8 <= dy <= my1 - 8, \
            "pin %d outside map panel" % num
        dots.append((num, dx, dy))
        lx, ly = dx + ldx, dy + ldy
        wname = d.textlength(name, font=fl)
        # label must stay inside the map panel
        lx = int(min(max(lx, mx0 + 2), mx1 - 2 - wname))
        ly = int(min(max(ly, my0 + 2), my1 - 2 - fl.size))
        labels.append((num, name, lx, ly, wname, fl.size))
    # (c) LAND-PIXEL CHECK (revisi b135; pelajaran b134): pusat SETIAP pin
    # harus berada di atas piksel DARATAN YANG DIGAMBAR, dicek dari warna
    # piksel pada layer peta -- bukan point-in-polygon terhadap poligon LAND
    # yang disederhanakan (poligon bisa tidak sama dengan yang tergambar).
    # Daratan = fill daratan atau outline pantainya. Pin 2 wajib lebih
    # ketat: seluruh lingkaran (r=6) + margin 1 px harus di atas fill
    # daratan -- sebelumnya seluruh pin 2 berada di Atlantik.
    # Revisi #2: TIDAK ADA pengecualian -- pusat SETIAP pin (1-10) harus di
    # atas daratan yang digambar. Pin 5 (KYIV) dan 6 (MOSCOW) kini lolos
    # karena poligon Rusia barat memperpanjang daratan Eropa ke lon 55;
    # pengecualian pin 5/6 dari revisi #1 sudah DIHAPUS.
    _lpix = layer.load()
    for _num, _dx, _dy in dots:
        _cx, _cy = _dx - mx0, _dy - my0
        _cc = _lpix[int(round(_cx)), int(round(_cy))][:3]
        assert _cc == (196, 208, 178) or _cc == (150, 165, 135), \
            "pin %d centre not on drawn land: %s" % (_num, _cc)
        if _num == 2:
            for _i in range(16):
                _a = _i * math.pi / 8
                for _r in (6, 7):
                    _c2 = _lpix[int(round(_cx + _r * math.cos(_a))),
                                int(round(_cy + _r * math.sin(_a)))][:3]
                    assert _c2 == (196, 208, 178), \
                        "pin 2 disc touches non-land at r=%d angle=%d: %s" % (
                            _r, int(math.degrees(_a)), _c2)
    for (n1, x1_, y1_) in dots:
        for (n2, x2_, y2_) in dots:
            if n1 < n2:
                assert ((x1_ - x2_) ** 2 + (y1_ - y2_) ** 2) ** 0.5 >= 13, \
                    "pins %d and %d too close" % (n1, n2)
    for n, name, lx, ly, wname, hh in labels:
        for n2, name2, lx2, ly2, w2, h2 in labels:
            if n < n2:
                assert lx + wname + 2 <= lx2 or lx2 + w2 + 2 <= lx or \
                    ly + hh + 2 <= ly2 or ly2 + h2 + 2 <= ly, \
                    "map labels %d and %d overlap" % (n, n2)
    for (num, dx, dy), (n, name, lx, ly, wname, hh) in zip(dots, labels):
        d.line([dx, dy, lx + wname / 2, ly + hh], fill=(90, 90, 90), width=1)
    for num, dx, dy in dots:
        d.ellipse([dx - 6, dy - 6, dx + 6, dy + 6], fill=DOT_RED, outline=(255, 255, 255), width=1)
        fn = F(8, True)
        ns = str(num)
        d.text((dx - d.textlength(ns, font=fn) / 2, dy - 4), ns, font=fn, fill=(255, 255, 255))
    for n, name, lx, ly, wname, hh in labels:
        d.text((lx, ly), name, font=fl, fill=navy)
        reg_text(lx, ly, lx + wname, ly + hh, panel, "map label %d" % n)
    # (b) pixel check per letter: no dot-red pixel inside any label char bbox
    px = img.load()
    for n, name, lx, ly, wname, hh in labels:
        cx = lx
        for ch in name:
            cw = d.textlength(ch, font=fl)
            for yy in range(int(ly), int(ly + hh)):
                for xx in range(int(cx), int(cx + cw) + 1):
                    r, g, b = px[xx, yy][:3]
                    assert not (r > 150 and g < 90 and b < 90), \
                        "dot red pixel inside label %d char %r" % (n, ch)
            cx += cw
    # legend PIN INDEX below the map, inside the panel
    ly = y0 + 258
    d.text((x0 + 10, ly), "PIN INDEX", font=F(9, True), fill=navy)
    reg_text(x0 + 10, ly, x0 + 10 + d.textlength("PIN INDEX", font=F(9, True)), ly + 9,
             panel, "pin index header")
    flg = F(9)
    entries = ["1 NYC\u2014Parade", "2 WASH.\u2014FCC", "3 LONDON\u2014Migration",
               "4 COLOGNE\u2014Plot", "5 KYIV\u2014Strike", "6 MOSCOW\u2014Budget",
               "7 GAZA\u2014Strike", "8 HORMUZ\u2014Mines", "9 BANGKOK\u2014Blast",
               "10 BOGOR\u2014Mine"]
    for i, e in enumerate(entries):
        ex = x0 + 10 + (i % 2) * 210
        ey = ly + 12 + (i // 2) * 12
        assert d.textlength(e, font=flg) <= 205
        d.text((ex, ey), e, font=flg, fill=(50, 50, 50))
        reg_text(ex, ey, ex + d.textlength(e, font=flg), ey + flg.size, panel,
                 "pin legend %d" % (i + 1))


def also_panel(d, panel, navy):
    x0, y0, x1, y1 = panel
    d.rectangle(panel, fill=(255, 255, 255), outline=(180, 180, 180), width=1)
    fh = F(11, True)
    ht = "ALSO TODAY \u2014 37 MORE STORIES"
    d.text((x0 + 10, y0 + 7), ht, font=fh, fill=navy)
    reg_text(x0 + 10, y0 + 7, x0 + 10 + d.textlength(ht, font=fh), y0 + 7 + fh.size,
             panel, "also header")
    f = F(9)
    colw, gap = 186, 8
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    for ci, items in enumerate(cols):
        cx = x0 + 10 + ci * (colw + gap)
        for ri, it in enumerate(items):
            yy = y0 + 28 + ri * 23
            lines = wrap(d, "\u2022 " + it, f, colw)
            assert len(lines) <= 2, "ALSO item wraps to %d lines: %s" % (len(lines), it)
            assert "\u2026" not in " ".join(lines)
            bottom = draw_lines(d, cx, yy, lines, f, (30, 30, 30), 11, panel,
                                "also %d" % (ci * 13 + ri))
            assert bottom <= yy + 23, "ALSO item overflows its row"


def render():
    img = Image.new("RGB", (W, H), (248, 246, 240))
    d = ImageDraw.Draw(img)
    navy, ink, gold = (16, 32, 64), (24, 24, 24), (176, 132, 24)
    red, blue = (178, 34, 34), (24, 90, 160)

    mast = (0, 0, W, 56)
    d.rectangle(mast, fill=navy)
    f1 = F(29, True)
    t1 = "THE WORLD IN ONE DAY"
    d.text((16, 12), t1, font=f1, fill=(255, 255, 255))
    reg_text(16, 12, 16 + d.textlength(t1, font=f1), 12 + f1.size, mast, "masthead title")
    fr = F(13, True)
    tr = "THURSDAY 26 NOVEMBER 2026  \u00b7  50 STORIES  \u00b7  10 REGIONS"
    d.text((W - 16 - d.textlength(tr, font=fr), 20), tr, font=fr, fill=(255, 214, 90))
    reg_text(W - 16 - d.textlength(tr, font=fr), 20, W - 16, 20 + fr.size, mast, "masthead date")

    dc = (8, 58, W - 8, 98)
    d.rectangle(dc, fill=(255, 240, 190), outline=gold, width=2)
    fl = F(11, True)
    lab = "DATE CHECK \u2014 NOT 26 NOV:"
    d.text((16, 61), lab, font=fl, fill=(120, 60, 0))
    reg_text(16, 61, 16 + d.textlength(lab, font=fl), 61 + fl.size, dc, "datecheck label")
    fd = F(10)
    for i, ln in enumerate([DATE_L1, DATE_L2]):
        assert d.textlength(ln, font=fd) <= 992, "datecheck line too wide"
        yy = 75 + i * 11
        d.text((16, yy), ln, font=fd, fill=(90, 50, 0))
        reg_text(16, yy, 16 + d.textlength(ln, font=fd), yy + fd.size, dc,
                 "datecheck line %d" % i)

    hero_pair_panel(img, d, (8, 102, 508, 298), HEROES[0], art_tanker, navy, ink, red, blue)
    hero_pair_panel(img, d, (516, 102, 1016, 298), HEROES[1], art_chart, navy, ink, red, blue)
    macy_banner(img, d, (8, 302, 1016, 430), navy, ink, red, blue)
    cards_grid(d, navy, ink, red)
    map_panel(img, d, (8, 624, 428, 954), navy)
    also_panel(d, (436, 624, 1016, 954), navy)

    # timeline strip (958..984): header + 6 items, no overlap
    tl = (8, 958, 1016, 984)
    d.rectangle(tl, fill=(16, 32, 64))
    fh = F(10, True)
    th = "THE DAY IN ORDER"
    d.text((16, 966), th, font=fh, fill=(255, 214, 90))
    reg_text(16, 966, 16 + d.textlength(th, font=fh), 966 + fh.size, tl, "timeline header")
    ft = F(9)
    hx1 = 16 + d.textlength(th, font=fh) + 14
    slot = (1016 - 16 - hx1) / 6.0
    for i, (tm, lb) in enumerate(TIMELINE):
        s = "%s  %s" % (tm, lb)
        assert d.textlength(s, font=ft) <= slot - 8, "timeline item too wide: %s" % s
        xx = hx1 + i * slot
        d.text((xx, 967), s, font=ft, fill=(255, 255, 255))
        reg_text(xx, 967, xx + d.textlength(s, font=ft), 967 + ft.size, tl,
                 "timeline item %d" % i)

    # footer (988..1020)
    ft2 = (8, 988, 1016, 1020)
    d.rectangle(ft2, fill=(240, 238, 232))
    ff = F(9)
    fs_ = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 Xinhua \u00b7 NPR  |  "
           "All dates Thursday 26 November 2026 unless noted  |  make.fun news-image-20261126")
    assert d.textlength(fs_, font=ff) <= 1000
    d.text(((W - d.textlength(fs_, font=ff)) / 2, 1000), fs_, font=ff, fill=(80, 80, 80))
    reg_text((W - d.textlength(fs_, font=ff)) / 2, 1000,
             (W + d.textlength(fs_, font=ff)) / 2, 1000 + ff.size, ft2, "footer")

    # ---- global asserts -----------------------------------------------------
    # (e) ART VS TEXT: zero intersection between any art box and any text box
    for ax0, ay0, ax1, ay1, alab in ARTBOXES:
        for tx0, ty0, tx1, ty1, _p, tlab in TEXTBOXES:
            assert not (ax0 < tx1 and tx0 < ax1 and ay0 < ty1 and ty0 < ay1), \
                "art %s overlaps text %s" % (alab, tlab)
    # (f) MAP PANEL VS PANEL: map panel bbox vs every other text box
    mapp = (8, 624, 428, 954)
    for tx0, ty0, tx1, ty1, _p, tlab in TEXTBOXES:
        if "map label" in tlab or "pin legend" in tlab or tlab == "map header" \
                or tlab == "pin index header":
            continue
        assert not (mapp[0] < tx1 and tx0 < mapp[2] and mapp[1] < ty1 and ty0 < mapp[3]), \
            "map panel overlaps text %s" % tlab
    return img


if __name__ == "__main__":
    img = render()
    img.save(OUT)
    print("saved", OUT, img.size)

