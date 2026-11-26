#!/usr/bin/env python3
"""Render the News Image entry: an original 1024x1024 front page for
Thursday 26 November 2026. All artwork is drawn with PIL primitives;
no photos, logos or copied images. Text is set in Noto Serif / Noto Sans."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 230)
INK = (20, 20, 20)
RED = (166, 25, 46)
BLUE = (23, 69, 110)
GREY = (90, 86, 78)
PANEL = (255, 253, 247)
PANEL_BLUE = (232, 238, 244)
PANEL_WARM = (247, 236, 224)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_D = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text_w(s, font):
    return d.textlength(s, font=font)

def wrap(s, font, max_w):
    words = s.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(t, font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(s, font, x, y, max_w, leading, fill=INK):
    for ln in wrap(s, font, max_w):
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

def rule(x0, y, x1, wdt=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)

def kicker(s, x, y, color=RED, size=20):
    d.text((x, y), s, font=F(SANS_B, size), fill=color)
    return y + size + 8

# ---------------- Masthead ----------------
rule(36, 26, 988, 4)
d.text((512, 38), "THE WORLD TODAY", font=F(SERIF_D, 88), fill=INK, anchor="ma")
d.text((512, 132), "T H U R S D A Y,  2 6  N O V E M B E R  2 0 2 6", font=F(SANS_B, 22), fill=INK, anchor="ma")
rule(36, 168, 988, 2)
d.text((36, 176), "WORLD NEWS IN ONE PAGE", font=F(SANS_B, 18), fill=GREY)
d.text((988, 176), "FIVE STORIES  •  ONE DAY", font=F(SANS_B, 18), fill=GREY, anchor="ra")
rule(36, 204, 988, 4)

# ---------------- Lead story: US tariffs ----------------
LX, LW = 36, 560
y = 226
y = kicker("TRADE WAR  •  WASHINGTON", LX, y)
y = para("U.S. SLAPS NEW TARIFFS ON 14 TRADING PARTNERS", F(SERIF_B, 50), LX, y, LW, 55)
y += 4
para("Washington proposes country-specific duties on China, the EU, Japan and India — up to 25% on Indian goods — in a sharp new escalation of the trade war.", F(SERIF, 21), LX, y, LW, 27)

# Lead illustration: globe + rising tariff bars (original drawing)
AX, AY, AW, AH = 624, 226, 364, 262
d.rounded_rectangle([AX, AY, AX + AW, AY + AH], radius=8, fill=PANEL_BLUE, outline=INK, width=2)
gx, gy, gr = AX + 92, AY + 108, 62
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=BLUE, outline=INK, width=2)
d.ellipse([gx - gr // 2, gy - gr, gx + gr // 2, gy + gr], outline=(246, 241, 230), width=2)
d.line([gx - gr, gy, gx + gr, gy], fill=(246, 241, 230), width=2)
d.arc([gx - gr, gy - gr // 2, gx + gr, gy + gr // 2], 200, 340, fill=(246, 241, 230), width=2)
bx = AX + 190
base = AY + AH - 46
for i, h in enumerate([42, 66, 92, 122]):
    x0 = bx + i * 42
    d.rectangle([x0, base - h, x0 + 30, base], fill=RED if i == 3 else BLUE, outline=INK, width=2)
d.line([bx - 8, base, bx + 168, base], fill=INK, width=3)
d.line([bx - 4, base - 128, bx + 160, base - 150], fill=RED, width=4)
d.polygon([(bx + 160, base - 150), (bx + 138, base - 152), (bx + 156, base - 128)], fill=RED)
d.text((AX + AW // 2, AY + AH - 34), "TARIFFS CLIMB", font=F(SANS_B, 16), fill=INK, anchor="ma")

rule(36, 508, 988, 2)

# ---------------- Panels with dedicated art column ----------------
def panel(x, y, w, h, fill, kicker_text, headline_text, body_text, art, kcolor=RED):
    d.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=fill, outline=INK, width=2)
    tx, tw = x + 18, w - 150
    ty = y + 14
    ty = kicker(kicker_text, tx, ty, color=kcolor)
    ty = para(headline_text, F(SERIF_B, 28), tx, ty, tw, 32)
    para(body_text, F(SERIF, 17), tx, ty + 6, tw, 21)
    # art column: vertical divider + centred drawing
    ax0 = x + w - 132
    d.line([(ax0, y + 12), (ax0, y + h - 12)], fill=(180, 175, 165), width=1)
    art(ax0 + 12, y + 14, 108, h - 28)

def art_flame(x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    d.polygon([(cx - 34, cy + 40), (cx - 20, cy - 6), (cx - 8, cy + 12), (cx, cy - 34), (cx + 12, cy + 6), (cx + 24, cy - 12), (cx + 34, cy + 40)], fill=(214, 90, 20), outline=INK, width=2)
    d.polygon([(cx - 16, cy + 40), (cx - 6, cy + 12), (cx + 4, cy + 26), (cx + 14, cy + 40)], fill=(245, 196, 60))

def art_ship(x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    d.polygon([(cx - 56, cy + 6), (cx + 56, cy + 6), (cx + 42, cy + 32), (cx - 42, cy + 32)], fill=BLUE, outline=INK, width=2)
    d.rectangle([cx - 32, cy - 18, cx - 6, cy + 6], fill=RED, outline=INK, width=2)
    d.rectangle([cx, cy - 18, cx + 26, cy + 6], fill=(245, 196, 60), outline=INK, width=2)
    d.line([cx + 20, cy - 38, cx + 20, cy - 18], fill=INK, width=3)

def art_jet(x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    d.polygon([(cx - 50, cy - 4), (cx + 34, cy - 4), (cx + 52, cy), (cx + 34, cy + 6), (cx - 50, cy + 6)], fill=INK)
    d.polygon([(cx - 44, cy - 4), (cx - 28, cy - 22), (cx - 20, cy - 4)], fill=INK)
    d.polygon([(cx - 8, cy + 6), (cx + 4, cy + 22), (cx + 12, cy + 6)], fill=INK)
    d.polygon([(cx + 18, cy - 4), (cx + 26, cy - 10), (cx + 30, cy - 4)], fill=INK)

def art_orbit(x, y, w, h):
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=BLUE, outline=INK, width=2)
    d.ellipse([cx - 52, cy - 18, cx + 52, cy + 18], outline=RED, width=3)
    d.ellipse([cx + 42, cy - 28, cx + 54, cy - 16], fill=RED, outline=INK, width=2)
    d.rectangle([cx - 32, cy - 4, cx - 24, cy + 4], fill=INK)
    d.rectangle([cx + 24, cy - 4, cx + 32, cy + 4], fill=INK)

panel(36, 522, 460, 200, PANEL_WARM,
      "DISASTER  •  CAIRO, EGYPT",
      "31 KILLED IN CAIRO TANKER FIRE",
      "A fuel tanker overturned and burst into flames on the Cairo ring road. At least 31 died, about 21 hurt, Egypt's health ministry said.",
      art_flame)
panel(528, 522, 460, 200, PANEL_BLUE,
      "CONFLICT  •  RED SEA",
      "HOUTHIS HIT SAUDI PORTS, REFINERY",
      "Yemen's Houthis say they hit Jeddah and Jizan ports and the Ras Tanura refinery. Oil rose on supply fears.",
      art_ship)
panel(36, 736, 460, 212, PANEL,
      "WAR IN UKRAINE",
      "UKRAINE HITS RUSSIAN AIRBASE",
      "Kyiv says five jets were hit at Savasleyka airfield; Moscow struck Kyiv as talks stall.",
      art_jet)
panel(528, 736, 460, 212, (226, 232, 240),
      "SPACE  •  TIANGONG STATION",
      "FIRST PAKISTANI ASTRONAUT ABOARD TIANGONG",
      "Muhammad Zeeshan Ali arrived on Shenzhou-24, the first foreigner aboard Tiangong.",
      art_orbit, kcolor=BLUE)

# ---------------- Ticker (auto-fit) ----------------
TY = 958
d.rectangle([0, TY, 1024, TY + 38], fill=INK)
d.text((36, TY + 8), "ALSO TODAY", font=F(SANS_B, 19), fill=(245, 196, 60))
tick = "Kim vows wider nuclear rollout  •  Nasdaq nears bear market  •  Macy's parade to Saturday  •  Liverpool 3–0 Brugge"
size = 18
while text_w(tick, F(SANS, size)) > 988 - 210 and size > 12:
    size -= 1
d.text((206, TY + 9), tick, font=F(SANS, size), fill=(246, 241, 230))

# ---------------- Footer ----------------
d.text((512, 1004), "Sources: Reuters World News Summary, One Turn, Newsquawk — 26 November 2026. All artwork drawn for this page.", font=F(SANS, 13), fill=GREY, anchor="ma")

img.save("entry.png")
print("saved")
