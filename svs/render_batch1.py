"""Soul Vision Studios — Batch 1: 20 luxury ad creatives (3 carousels x5 @4:5 + 5 stories @9:16)."""
import os, sys
sys.path.insert(0, "/home/user/CAROUSEL/svs")
from lib_design import *  # noqa
from PIL import ImageDraw

OUT = "/home/user/CAROUSEL/svs/batch1/out"
os.makedirs(OUT, exist_ok=True)
SS = 2

P = {
    "couple":       "C0310.00_02_28_11.Still005 2.jpg",
    "veil_close":   "C0310.00_05_28_23.Still009.jpg",
    "veil_garden":  "C0310.00_05_59_08.Still010.jpg",
    "veil_palms":   "C0310.00_07_19_09.Still012.jpg",
    "mosaic_bride": "DSC04792.jpg",
    "mosaic_wide":  "DSC04921.jpg",
    "bw_kiss":      "DSC04979.jpg",
    "mandap_smile": "DSC05841.jpg",
    "ritual":       "DSC05892.jpg",
    "corridor":     "MEG02349.jpg",
}
FOCUS = {
    "couple": (0.46, 0.42), "veil_close": (0.45, 0.45), "veil_garden": (0.5, 0.42),
    "veil_palms": (0.5, 0.4), "mosaic_bride": (0.5, 0.55), "mosaic_wide": (0.5, 0.6),
    "bw_kiss": (0.47, 0.45), "mandap_smile": (0.5, 0.4), "ritual": (0.55, 0.45),
    "corridor": (0.5, 0.5),
}

W, H = 1080, 1350          # 4:5
SW, SH = 1080, 1920        # 9:16

IV75 = (238, 231, 216, 190)
GOLD_DARK_SOLID = (146, 113, 50)
BROWN_SOFT = (92, 74, 52)


def head(img, cx, y, ss, text, family, weight, style, size, fill, tracking=0, line_gap=1.06, align="center"):
    font = F((family, weight), style, int(size * ss))
    layer = text_layer(text, font, fill, tracking=tracking * ss, line_gap=line_gap)
    if align == "center":
        paste_center(img, layer, cx, y, ss)
    else:
        paste(img, layer, cx, y, ss)
    return layer


def brand(img, cx, y, ss, light=True, scale=1.0):
    c1 = GOLD_LT if light else GOLD_DARK_SOLID
    c2 = (176, 162, 138) if light else (105, 88, 62)
    eyebrow(img, cx, y, ss, "SOUL VISION STUDIOS", color=c1, size=int(27 * scale), tracking=9 * scale)
    eyebrow(img, cx, y + int(38 * scale), ss, "WEDDING PHOTOGRAPHY & FILMS · HYDERABAD",
            color=c2, size=int(17.5 * scale), tracking=5.4 * scale)


def place(img, key, x, y, w, h, ss, radius=16, gray=False, warm=0.0, border_alpha=130,
          zoom=1.0, focus=None):
    layer = rounded_photo(P[key], w, h, ss, focus=focus or FOCUS[key], radius=radius,
                          grayscale=gray, warm=warm, border_alpha=border_alpha, zoom=zoom)
    img.paste(layer, (int(x * ss), int(y * ss)), layer)


def strip3(img, y, h, ss, keys, margin=64, gap=14, radius=16, gray_idx=None, captions=None, cap_color=GOLD_LT):
    total = W - 2 * margin
    w = (total - gap * 2) / 3
    for i, k in enumerate(keys):
        x = margin + i * (w + gap)
        place(img, k, x, y, w, h, ss, gray=(gray_idx == i))
        if captions:
            eyebrow(img, x + w / 2, y + h + 34, ss, captions[i], color=cap_color, size=21, tracking=5)


def strip2(img, y, h, ss, keys, margin=64, gap=16, radius=16, gray_first=False):
    total = W - 2 * margin
    w = (total - gap) / 2
    for i, k in enumerate(keys):
        x = margin + i * (w + gap)
        place(img, k, x, y, w, h, ss, gray=(gray_first and i == 0))


# ============================================================ CAROUSEL 1 — "2027" (NOIR)
def c1s1():
    img = canvas(W, H, SS, "noir"); ss = SS
    inset_frame(img, W, H, ss, m=30, alpha=80)
    brand(img, W / 2, 104, ss)
    head(img, W / 2, 360, ss, "2027", "montserrat", 900, "normal", 268, ("g",), tracking=-6)
    # gradient flag
    # (handled below via custom: replace)
    head(img, W / 2, 556, ss, "JANUARY + FEBRUARY DATES ARE FILLING FAST",
         "montserrat", 600, "normal", 27, IVORY, tracking=5.2)
    hairline(img, W / 2 - 90, 620, W / 2 + 90, 620, ss, alpha=150)
    strip2(img, 672, 408, ss, ["ritual", "couple"])
    pill(img, W / 2, 1172, ss, 'DM "2027" TO CHECK YOUR DATES')
    footer_link(img, W / 2, 1286, ss)
    finish(img, W, H, ss, save_path=f"{OUT}/C1_2027_S1_cover.png")


def c1s2():
    img = canvas(W, H, SS, (10, 8, 6)); ss = SS
    img.alpha_composite(fullbleed(P["bw_kiss"], W, H, ss, focus=FOCUS["bw_kiss"], grayscale=True))
    img.alpha_composite(top_scrim((W * ss, H * ss), ss, a=0.78, h_frac=0.34))
    img.alpha_composite(lin_scrim((W * ss, H * ss), ss, top_a=0.0, mid_a=0.26, bot_a=0.95))
    eyebrow(img, W / 2, 92, ss, "SOUL VISION STUDIOS ◆ EST. HYDERABAD", color=GOLD_LT, size=22, tracking=6)
    eyebrow(img, W / 2, 700, ss, "ONLY 6 WEEKENDS · JAN–FEB 2027", color=GOLD_LT, size=25, tracking=6.5)
    head(img, W / 2, 810, ss, "Only 6 weekends", "playfair", 700, "normal", 82, IVORY)
    head(img, W / 2, 918, ss, "remain for Jan–Feb.", "cormorant", 600, "italic", 92, GOLD_LT)
    head(img, W / 2, 1030, ss, "Peak dates go first.", "montserrat", 500, "normal", 29, IV75, tracking=1.5)
    swipe_hint(img, W / 2, 1272, ss)
    finish(img, W, H, ss, save_path=f"{OUT}/C1_2027_S2_scarcity.png")


def c1s3():
    img = canvas(W, H, SS, "noir"); ss = SS
    brand(img, W / 2, 92, ss, scale=0.85)
    place(img, "mosaic_bride", 64, 190, 420, 1000, ss)
    x = 540
    eyebrow(img, x, 300, ss, "THE PROMISE", color=GOLD_LT, size=24, tracking=7, align="l")
    head(img, x, 400, ss, "Pick your date.", "playfair", 700, "normal", 62, IVORY, align="left")
    head(img, x, 486, ss, "We'll protect it.", "cormorant", 600, "italic", 68, GOLD_LT, align="left")
    hairline(img, x, 560, x + 180, 560, ss, alpha=160)
    items = ["PHOTOGRAPHY", "CINEMATIC FILM", "FINE-ART ALBUM"]
    y = 640
    d = ImageDraw.Draw(img)
    for it in items:
        diamond(d, x + 5, y + 14, 7, GOLD_LT + (255,), ss=ss)
        head(img, x + 30, y, ss, it, "montserrat", 600, "normal", 27, IVORY, tracking=4.5, align="left")
        y += 74
    head(img, x, 920, ss, "Two artists. One story.", "cormorant", 500, "italic", 40, (214, 200, 176), align="left")
    pill(img, W / 2, 1244, ss, 'APPLY FOR JAN–FEB 2027', size=26, h=66)
    finish(img, W, H, ss, save_path=f"{OUT}/C1_2027_S3_protect.png")


def c1s4():
    img = canvas(W, H, SS, "noir"); ss = SS
    eyebrow(img, W / 2, 132, ss, "A PRIVATE GIFT · WINTER 2027", color=GOLD_LT, size=25, tracking=7.5)
    head(img, W / 2, 280, ss, "Complimentary", "playfair", 700, "normal", 96, IVORY)
    head(img, W / 2, 400, ss, "Pre-Wedding Shoot", "cormorant", 600, "italic", 104, GOLD_LT)
    hairline(img, W / 2 - 110, 508, W / 2 + 110, 508, ss, alpha=150)
    head(img, W / 2, 576, ss, "For the first 6 couples who reserve\ntheir January–February 2027 date.",
         "montserrat", 500, "normal", 29, IV75, tracking=1.2, line_gap=1.5)
    strip3(img, 716, 396, ss, ["veil_garden", "corridor", "mandap_smile"])
    pill(img, W / 2, 1224, ss, 'DM "OFFER" TO CLAIM YOUR DATE', size=27, h=70)
    footer_link(img, W / 2, 1312, ss, color=(150, 134, 108), size=18)
    finish(img, W, H, ss, save_path=f"{OUT}/C1_2027_S4_offer.png")


def c1s5():
    img = canvas(W, H, SS, "noir"); ss = SS
    inset_frame(img, W, H, ss, m=30, alpha=70)
    eyebrow(img, W / 2, 118, ss, "SOUL VISION STUDIOS ◆ BY APPLICATION", color=GOLD_LT, size=23, tracking=6.5)
    head(img, W / 2, 280, ss, "Apply for your", "playfair", 700, "normal", 88, IVORY)
    head(img, W / 2, 400, ss, "2027 date.", "cormorant", 600, "italic", 100, GOLD_LT)
    head(img, W / 2, 528, ss, "Six dates remain. The rest are gone.", "montserrat", 500, "normal", 28, IV75, tracking=1.5)
    strip3(img, 616, 340, ss, ["mandap_smile", "veil_close", "ritual"])
    pill(img, W / 2, 1074, ss, 'DM "2027" TO APPLY', size=30, h=78)
    eyebrow(img, W / 2, 1188, ss, "COLLECTIONS FROM ₹1.5 LAKH", color=GOLD_LT, size=26, tracking=6)
    footer_link(img, W / 2, 1288, ss, color=(150, 134, 108), size=18)
    finish(img, W, H, ss, save_path=f"{OUT}/C1_2027_S5_cta.png")


# fix: c1s1 headline gradient — redo with gold gradient
def c1s1():
    img = canvas(W, H, SS, "noir"); ss = SS
    inset_frame(img, W, H, ss, m=30, alpha=80)
    brand(img, W / 2, 104, ss)
    font = F(("montserrat", 900), "normal", int(268 * ss))
    layer = text_layer("2027", font, None, tracking=-6 * ss, gradient=True, grad_angle="v")
    paste_center(img, layer, W / 2, 372, ss)
    head(img, W / 2, 566, ss, "JANUARY + FEBRUARY DATES ARE FILLING FAST",
         "montserrat", 600, "normal", 27, IVORY, tracking=5.2)
    hairline(img, W / 2 - 90, 630, W / 2 + 90, 630, ss, alpha=150)
    strip2(img, 680, 400, ss, ["ritual", "couple"])
    pill(img, W / 2, 1178, ss, 'DM "2027" TO CHECK YOUR DATES')
    footer_link(img, W / 2, 1288, ss, color=(150, 134, 108), size=18)
    finish(img, W, H, ss, save_path=f"{OUT}/C1_2027_S1_cover.png")


# ============================================================ CAROUSEL 2 — "Crafted" (CHAMPAGNE)
def c2s1():
    img = canvas(W, H, SS, "champagne"); ss = SS
    eyebrow(img, W / 2, 112, ss, "THE SOUL VISION COLLECTION", color=GOLD_DARK_SOLID, size=24, tracking=8)
    head(img, W / 2, 216, ss, "Crafted for couples", "playfair", 700, "normal", 74, INK)
    head(img, W / 2, 316, ss, "who expect more.", "playfair", 700, "italic", 76, BROWN)
    # 2x2 mosaic
    m, gap = 64, 14
    gw = (W - 2 * m - gap) / 2
    gh = 268
    y0 = 412
    place(img, "couple", m, y0, gw, gh, ss)
    place(img, "mandap_smile", m + gw + gap, y0, gw, gh, ss)
    place(img, "mosaic_bride", m, y0 + gh + gap, gw, gh, ss, focus_override=None) if False else None
    place(img, "mosaic_bride", m, y0 + gh + gap, gw, gh, ss, zoom=1.55, focus=(0.5, 0.62))
    place(img, "corridor", m + gw + gap, y0 + gh + gap, gw, gh, ss)
    badge_svs(img, W / 2, y0 + gh + gap / 2, 62, ss, dark=True)
    pill(img, W / 2, 1068, ss, "APPLY FOR JAN–FEB 2027", size=29, h=76)
    eyebrow(img, W / 2, 1180, ss, "WEDDING COLLECTIONS FROM ₹1.5 LAKH", color=BROWN_SOFT, size=23, tracking=5)
    footer_link(img, W / 2, 1282, ss, color=(128, 108, 78), size=18)
    finish(img, W, H, ss, save_path=f"{OUT}/C2_Crafted_S1_cover.png")


def c2s2():
    img = canvas(W, H, SS, (12, 9, 6)); ss = SS
    img.alpha_composite(fullbleed(P["couple"], W, H, ss, focus=(0.46, 0.38), warm=0.4))
    img.alpha_composite(top_scrim((W * ss, H * ss), ss, a=0.55, h_frac=0.26))
    img.alpha_composite(lin_scrim((W * ss, H * ss), ss, top_a=0.0, mid_a=0.1, bot_a=0.92))
    eyebrow(img, W / 2, 92, ss, "SOUL VISION STUDIOS ◆ POSITIONING", color=GOLD_LT, size=22, tracking=6)
    head(img, W / 2, 906, ss, "We don't shoot weddings.", "playfair", 700, "normal", 68, IVORY)
    head(img, W / 2, 1014, ss, "We author them.", "cormorant", 600, "italic", 88, GOLD_LT)
    head(img, W / 2, 1132, ss, "Cinematic coverage for couples who expect more.",
         "montserrat", 500, "normal", 26, IV75, tracking=1.5)
    swipe_hint(img, W / 2, 1274, ss)
    finish(img, W, H, ss, save_path=f"{OUT}/C2_Crafted_S2_author.png")


def c2s3():
    img = canvas(W, H, SS, "champagne"); ss = SS
    eyebrow(img, W / 2, 104, ss, "SELECTED FRAMES · 2026 SEASON", color=GOLD_DARK_SOLID, size=23, tracking=7)
    head(img, W / 2, 188, ss, "Every laugh. Every tear.", "playfair", 700, "normal", 57, INK)
    head(img, W / 2, 264, ss, "Every ritual. Kept forever.", "playfair", 700, "italic", 58, BROWN)
    m, gap = 64, 14
    place(img, "corridor", m, 348, W - 2 * m, 420, ss)
    w3 = (W - 2 * m - 2 * gap) / 3
    keys = ["veil_close", "ritual", "bw_kiss"]
    for i, k in enumerate(keys):
        place(img, k, m + i * (w3 + gap), 782, w3, 340, ss, gray=(k == "bw_kiss"))
    footer_link(img, W / 2, 1236, ss, color=(128, 108, 78), size=18)
    finish(img, W, H, ss, save_path=f"{OUT}/C2_Crafted_S3_gallery.png")


def c2s4():
    img = canvas(W, H, SS, "champagne"); ss = SS
    eyebrow(img, W / 2, 150, ss, "THE INVESTMENT", color=GOLD_DARK_SOLID, size=25, tracking=9)
    head(img, W / 2, 262, ss, "Collections from", "playfair", 600, "normal", 58, INK)
    font = F(("montserrat", 800), "normal", int(118 * ss))
    layer = text_layer("₹1.5 LAKH", font, GOLD_DARK_SOLID, tracking=1 * ss)
    paste_center(img, layer, W / 2, 408, ss)
    hairline(img, W / 2 - 130, 512, W / 2 + 130, 512, ss, color=GOLD_DARK_SOLID, alpha=170)
    eyebrow(img, W / 2, 580, ss, "PHOTOGRAPHY ◆ CINEMATIC FILM ◆ FINE-ART ALBUM",
            color=INK_SOFT, size=23, tracking=4.6)
    head(img, W / 2, 676, ss, "Published openly — so the right couples\nreach out first.",
         "cormorant", 500, "italic", 42, BROWN_SOFT, line_gap=1.42)
    strip2(img, 826, 384, ss, ["mosaic_wide", "veil_garden"])
    footer_link(img, W / 2, 1290, ss, color=(128, 108, 78), size=18)
    finish(img, W, H, ss, save_path=f"{OUT}/C2_Crafted_S4_investment.png")


def c2s5():
    img = canvas(W, H, SS, "champagne"); ss = SS
    eyebrow(img, W / 2, 122, ss, "JANUARY + FEBRUARY 2027", color=GOLD_DARK_SOLID, size=24, tracking=8)
    head(img, W / 2, 234, ss, "Now open for", "playfair", 700, "normal", 78, INK)
    head(img, W / 2, 340, ss, "applications.", "playfair", 700, "italic", 82, BROWN)
    place(img, "veil_close", 180, 446, 720, 480, ss, radius=20)
    pill(img, W / 2, 1040, ss, 'APPLY — DM "2027"', size=30, h=78)
    eyebrow(img, W / 2, 1156, ss, "COMPLIMENTARY PRE-WEDDING · FIRST 6 BOOKINGS",
            color=BROWN_SOFT, size=21, tracking=4.5)
    footer_link(img, W / 2, 1264, ss, color=(128, 108, 78), size=18)
    finish(img, W, H, ss, save_path=f"{OUT}/C2_Crafted_S5_cta.png")


# ============================================================ CAROUSEL 3 — "Every ritual" (NOIR)
def c3s1():
    img = canvas(W, H, SS, "noir"); ss = SS
    brand(img, W / 2, 94, ss, scale=0.9)
    head(img, W / 2, 218, ss, "Every laugh. Every tear.", "playfair", 700, "normal", 62, IVORY)
    head(img, W / 2, 310, ss, "Every ritual. Kept forever.", "cormorant", 600, "italic", 76, GOLD_LT)
    # mosaic: big left + 2 stacked right
    m, gap = 64, 14
    lw = 556
    rw = W - 2 * m - lw - gap
    y0, th = 424, 360
    place(img, "mandap_smile", m, y0, lw, th * 2 + gap, ss, focus_override=None) if False else None
    place(img, "mandap_smile", m, y0, lw, th * 2 + gap, ss)
    place(img, "couple", m + lw + gap, y0, rw, th, ss)
    place(img, "ritual", m + lw + gap, y0 + th + gap, rw, th, ss)
    pill(img, W / 2, 1244, ss, 'DM "WEDDING" TO APPLY', size=28, h=72)
    finish(img, W, H, ss, save_path=f"{OUT}/C3_Ritual_S1_cover.png")


def c3s2():
    img = canvas(W, H, SS, (10, 8, 6)); ss = SS
    img.alpha_composite(fullbleed(P["mandap_smile"], W, H, ss, focus=(0.5, 0.38), warm=0.3))
    img.alpha_composite(top_scrim((W * ss, H * ss), ss, a=0.55, h_frac=0.26))
    img.alpha_composite(lin_scrim((W * ss, H * ss), ss, top_a=0.0, mid_a=0.08, bot_a=0.9))
    eyebrow(img, W / 2, 92, ss, "SOUL VISION STUDIOS ◆ WEDDING FILMS", color=GOLD_LT, size=22, tracking=6)
    head(img, W / 2, 948, ss, "Your wedding day,", "playfair", 700, "normal", 72, IVORY)
    head(img, W / 2, 1056, ss, "told like a film.", "cormorant", 600, "italic", 86, GOLD_LT)
    swipe_hint(img, W / 2, 1272, ss)
    finish(img, W, H, ss, save_path=f"{OUT}/C3_Ritual_S2_film.png")


def c3s3():
    img = canvas(W, H, SS, "noir"); ss = SS
    eyebrow(img, W / 2, 116, ss, "THE RITUALS WE KEEP", color=GOLD_LT, size=24, tracking=7.5)
    head(img, W / 2, 214, ss, "We stay for the small things.", "playfair", 700, "normal", 58, IVORY)
    strip3(img, 316, 660, ss, ["veil_close", "ritual", "corridor"],
           captions=["THE GLANCE", "THE RITUAL", "THE VOWS"])
    head(img, W / 2, 1108, ss, "Eight hours. Two hundred moments. One archive.",
         "cormorant", 500, "italic", 40, (216, 202, 178))
    footer_link(img, W / 2, 1258, ss, color=(150, 134, 108), size=18)
    finish(img, W, H, ss, save_path=f"{OUT}/C3_Ritual_S3_strip.png")


def c3s4():
    img = canvas(W, H, SS, "noir"); ss = SS
    eyebrow(img, W / 2, 158, ss, "LIMITED WINTER OFFER", color=GOLD_LT, size=25, tracking=8)
    head(img, W / 2, 306, ss, "Your pre-wedding,", "playfair", 700, "normal", 84, IVORY)
    head(img, W / 2, 424, ss, "on the house.", "cormorant", 600, "italic", 96, GOLD_LT)
    head(img, W / 2, 560, ss, "Reserve any Jan–Feb 2027 date · First 6 couples only",
         "montserrat", 500, "normal", 27, IV75, tracking=1.5)
    strip2(img, 664, 476, ss, ["veil_garden", "couple"])
    pill(img, W / 2, 1244, ss, 'DM "OFFER" FOR DETAILS', size=28, h=72)
    finish(img, W, H, ss, save_path=f"{OUT}/C3_Ritual_S4_offer.png")


def c3s5():
    img = canvas(W, H, SS, "noir"); ss = SS
    inset_frame(img, W, H, ss, m=30, alpha=75)
    eyebrow(img, W / 2, 140, ss, "SOUL VISION STUDIOS ◆ HYDERABAD", color=GOLD_LT, size=23, tracking=6.5)
    head(img, W / 2, 316, ss, "Your date isn't", "playfair", 700, "normal", 88, IVORY)
    head(img, W / 2, 436, ss, "reserved yet.", "cormorant", 600, "italic", 98, GOLD_LT)
    head(img, W / 2, 570, ss, "Apply before the calendar closes.", "montserrat", 500, "normal", 29, IV75, tracking=1.5)
    m, gap = 64, 14
    w3 = (W - 2 * m - 2 * gap) / 3
    place(img, "bw_kiss", m, 660, w3, 336, ss, gray=True)
    place(img, "mosaic_bride", m + w3 + gap, 660, w3, 336, ss, zoom=1.4, focus=(0.5, 0.6))
    place(img, "veil_close", m + 2 * (w3 + gap), 660, w3, 336, ss)
    pill(img, W / 2, 1120, ss, 'DM "2027" TO APPLY', size=30, h=78)
    eyebrow(img, W / 2, 1234, ss, "FROM ₹1.5 LAKH ◆ 6 DATES LEFT", color=GOLD_LT, size=25, tracking=5.5)
    footer_link(img, W / 2, 1286, ss, color=(150, 134, 108), size=17)
    finish(img, W, H, ss, save_path=f"{OUT}/C3_Ritual_S5_cta.png")


# ============================================================ STORIES (9:16)
def st1():
    img = canvas(SW, SH, SS, (10, 8, 6)); ss = SS
    img.alpha_composite(fullbleed(P["veil_garden"], SW, SH, ss, focus=(0.5, 0.3), warm=0.2))
    img.alpha_composite(top_scrim((SW * ss, SH * ss), ss, a=0.6, h_frac=0.22))
    img.alpha_composite(lin_scrim((SW * ss, SH * ss), ss, top_a=0.0, mid_a=0.2, bot_a=0.94))
    brand(img, SW / 2, 130, ss, scale=0.95)
    head(img, SW / 2, 706, ss, "Your love story.", "playfair", 700, "normal", 78, IVORY)
    head(img, SW / 2, 820, ss, "Told like a film.", "cormorant", 600, "italic", 90, GOLD_LT)
    # price card
    cx0, cy0, cw, ch = 72, 1140, SW - 144, 210
    grad = gold_image(int(cw * ss), int(ch * ss), "h").convert("RGBA")
    mask = Image.new("L", (int(cw * ss), int(ch * ss)), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, int(cw * ss) - 1, int(ch * ss) - 1], radius=int(28 * ss), fill=255)
    grad.putalpha(mask)
    img.paste(grad, (int(cx0 * ss), int(cy0 * ss)), grad)
    eyebrow(img, cx0 + 46, cy0 + 54, ss, "WEDDING PACKAGE", color=(36, 26, 12), size=24, tracking=5,
            diamondize=False, align="l")
    head(img, cx0 + 46, cy0 + 96, ss, "₹1.5 LAKH", "montserrat", 800, "normal", 66, (28, 20, 10), align="left")
    eyebrow(img, cx0 + cw * 0.74, cy0 + 70, ss, "+ FREE", color=(28, 20, 10), size=42, tracking=2, diamondize=False)
    eyebrow(img, cx0 + cw * 0.74, cy0 + 148, ss, "PRE-WEDDING SHOOT", color=(44, 32, 16), size=23, tracking=4, diamondize=False)
    pill(img, SW / 2, 1470, ss, 'DM "OFFER" TO BOOK YOUR DATE', size=30, h=84, w=SW - 144)
    head(img, SW / 2, 1610, ss, "First 6 January–February bookings.", "montserrat", 500, "normal", 27, IV75, tracking=1.5)
    footer_link(img, SW / 2, 1830, ss, color=(150, 134, 108), size=19)
    finish(img, SW, SH, ss, grain=4.5, save_path=f"{OUT}/ST1_price.png")


def st2():
    img = canvas(SW, SH, SS, "noir"); ss = SS
    inset_frame(img, SW, SH, ss, m=34, alpha=80)
    eyebrow(img, SW / 2, 176, ss, "JANUARY + FEBRUARY 2027", color=GOLD_LT, size=27, tracking=8)
    font = F(("montserrat", 900), "normal", int(188 * ss))
    layer = text_layer("4 DATES", font, None, tracking=-2 * ss, gradient=True)
    paste_center(img, layer, SW / 2, 408, ss)
    head(img, SW / 2, 566, ss, "REMAIN FOR THE WINTER SEASON", "montserrat", 600, "normal", 33, IVORY, tracking=6.5)
    hairline(img, SW / 2 - 110, 646, SW / 2 + 110, 646, ss, alpha=150)
    place(img, "mosaic_wide", 72, 720, SW - 144, 380, ss)
    place(img, "couple", 72, 1116, SW - 144, 380, ss)
    head(img, SW / 2, 1600, ss, "Pick your date.", "playfair", 700, "normal", 64, IVORY)
    head(img, SW / 2, 1690, ss, "We'll protect it.", "cormorant", 600, "italic", 72, GOLD_LT)
    pill(img, SW / 2, 1826, ss, 'LOCK YOUR DATE — DM "2027"', size=28, h=74)
    finish(img, SW, SH, ss, save_path=f"{OUT}/ST2_scarcity.png")


def st3():
    img = canvas(SW, SH, SS, (10, 9, 8)); ss = SS
    img.alpha_composite(fullbleed(P["bw_kiss"], SW, SH, ss, focus=(0.47, 0.42), grayscale=True))
    img.alpha_composite(top_scrim((SW * ss, SH * ss), ss, a=0.5, h_frac=0.22))
    img.alpha_composite(lin_scrim((SW * ss, SH * ss), ss, top_a=0.0, mid_a=0.1, bot_a=0.9))
    eyebrow(img, SW / 2, 150, ss, "SOUL VISION STUDIOS ◆ HYDERABAD", color=GOLD_LT, size=24, tracking=6.5)
    head(img, SW / 2, 1396, ss, "Not just photos.", "playfair", 700, "normal", 78, IVORY)
    head(img, SW / 2, 1510, ss, "A film you'll rewatch for life.", "cormorant", 600, "italic", 82, GOLD_LT)
    pill(img, SW / 2, 1700, ss, "APPLY FOR 2027", size=28, h=76, fill="outline", color=GOLD_LT, fg=IVORY)
    finish(img, SW, SH, ss, save_path=f"{OUT}/ST3_editorial_bw.png")


def st4():
    img = canvas(SW, SH, SS, (10, 8, 6)); ss = SS
    img.alpha_composite(fullbleed(P["ritual"], SW, SH, ss, focus=(0.55, 0.42), warm=0.35))
    img.alpha_composite(top_scrim((SW * ss, SH * ss), ss, a=0.55, h_frac=0.24))
    img.alpha_composite(lin_scrim((SW * ss, SH * ss), ss, top_a=0.0, mid_a=0.1, bot_a=0.93))
    eyebrow(img, SW / 2, 150, ss, "EVERY RITUAL · EVERY GLANCE", color=GOLD_LT, size=25, tracking=7)
    head(img, SW / 2, 1302, ss, "Every laugh. Every tear.", "playfair", 700, "normal", 68, IVORY)
    head(img, SW / 2, 1410, ss, "Every ritual. Kept forever.", "cormorant", 600, "italic", 80, GOLD_LT)
    pill(img, SW / 2, 1600, ss, 'DM "WEDDING" TO APPLY', size=30, h=82, w=SW - 200)
    eyebrow(img, SW / 2, 1740, ss, "JAN–FEB 2027 · 6 DATES · FROM ₹1.5 LAKH",
            color=GOLD_LT, size=23, tracking=4.5)
    footer_link(img, SW / 2, 1848, ss, color=(150, 134, 108), size=18)
    finish(img, SW, SH, ss, save_path=f"{OUT}/ST4_ritual.png")


def st5():
    img = canvas(SW, SH, SS, "champagne"); ss = SS
    place(img, "veil_close", 72, 148, SW - 144, 740, ss, radius=24)
    badge_svs(img, SW - 168, 856, 74, ss, dark=True)
    eyebrow(img, SW / 2, 1024, ss, "THE SOUL VISION COLLECTION", color=GOLD_DARK_SOLID, size=25, tracking=8)
    head(img, SW / 2, 1150, ss, "Looking for someone", "playfair", 700, "normal", 76, INK)
    head(img, SW / 2, 1264, ss, "who expects more?", "playfair", 700, "italic", 84, BROWN)
    head(img, SW / 2, 1416, ss, "Jan–Feb 2027 · By application · 6 dates",
         "montserrat", 600, "normal", 29, INK_SOFT, tracking=2.5)
    pill(img, SW / 2, 1580, ss, 'APPLY — DM "2027"', size=31, h=86, w=SW - 240)
    eyebrow(img, SW / 2, 1730, ss, "COMPLIMENTARY PRE-WEDDING ON SELECT BOOKINGS",
            color=BROWN_SOFT, size=22, tracking=4)
    footer_link(img, SW / 2, 1848, ss, color=(128, 108, 78), size=18)
    finish(img, SW, SH, ss, save_path=f"{OUT}/ST5_positioning.png")


ALL = [c1s1, c1s2, c1s3, c1s4, c1s5,
       c2s1, c2s2, c2s3, c2s4, c2s5,
       c3s1, c3s2, c3s3, c3s4, c3s5,
       st1, st2, st3, st4, st5]

if __name__ == "__main__":
    only = sys.argv[1:] if len(sys.argv) > 1 else None
    for fn in ALL:
        if only and fn.__name__ not in only:
            continue
        fn()
        print("✓", fn.__name__)
    print("done:", len(os.listdir(OUT)), "files in", OUT)
