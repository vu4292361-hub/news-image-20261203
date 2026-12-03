#!/usr/bin/env python3
"""Draw the 3 Dec 2026 world-news front page, 1024x1024 PNG, with PIL only.
All text is set in code (DejaVu Sans) so no glyph is ever AI-generated.
Stories verified 2026-12-03 against CNN / AP / WSJ / BBC / Al Jazeera digests.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (26, 26, 26)
MUTED = (90, 84, 72)
NAVY = (31, 58, 95)
RED = (179, 38, 30)
RULE = (180, 172, 156)
CARD = (255, 253, 247)

F_TITLE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 54)
F_DATE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 26)
F_LEAD = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
F_LEAD_BODY = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 25)
F_KICK = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
F_HEAD = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 27)
F_BODY = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 21)
F_FOOT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)

def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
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

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# --- masthead ---
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((32, 22), "THE WORLD IN ONE PAGE", font=F_TITLE, fill=(255, 255, 255))
d.text((32, 82), "THURSDAY  3  DECEMBER  2026", font=F_DATE, fill=(205, 214, 230))
d.text((W - 32, 82), "7 STORIES  •  ONE IMAGE", font=F_DATE, fill=(205, 214, 230), anchor="ra")

# --- lead story: Buffett ---
y = 142
d.text((32, y), "OBITUARY  •  MARKETS", font=F_KICK, fill=RED)
y += 32
d.text((32, y), "Buffett dies at 96", font=F_LEAD, fill=INK)
y += 58
lead_body = ("Berkshire Hathaway says the \u201cOracle of Omaha\u201d died on Tuesday, "
             "ending a six-decade run that built a $1.1 trillion empire.")
for line in wrap(d, lead_body, F_LEAD_BODY, W - 64):
    d.text((32, y), line, font=F_LEAD_BODY, fill=(58, 54, 46))
    y += 33
y += 14
d.line([32, y, W - 32, y], fill=RULE, width=2)
y += 18

# --- grid: 2 cols x 3 rows ---
stories = [
    ("UKRAINE", "Kyiv struck: 25 killed",
     "Russian drone and missile strikes across Ukraine killed at least 25 and damaged the German embassy in Kyiv."),
    ("WASHINGTON", "Senate passes Epstein files bill",
     "Senators voted unanimously to force the release of more Epstein files, a day after the House passed it 419\u20134."),
    ("TECH", "Nvidia chief grilled on China chips",
     "CEO Jensen Huang faced Congress over chips allegedly reaching China."),
    ("BEIJING", "Kim meets Xi in Beijing",
     "North Korea\u2019s Kim Jong Un held talks with Xi Jinping on his first state visit to China."),
    ("RIYADH", "Missile debris hurts four in Riyadh",
     "Debris from an intercepted Houthi missile injured four in the Saudi capital."),
    ("CONGO", "Ebola vaccine trial begins",
     "Doctors in Congo began testing a vaccine against an Ebola strain that has killed more than 6,000 people."),
]
col_w = (W - 64 - 24) // 2
row_h = 204
gx0, gy0 = 32, y
for i, (kick, head, body) in enumerate(stories):
    cx = gx0 + (i % 2) * (col_w + 24)
    cy = gy0 + (i // 2) * row_h
    d.rounded_rectangle([cx, cy, cx + col_w, cy + row_h - 16], radius=10,
                        fill=CARD, outline=RULE, width=1)
    d.text((cx + 18, cy + 12), kick, font=F_KICK, fill=RED)
    hy = cy + 40
    for line in wrap(d, head, F_HEAD, col_w - 36):
        d.text((cx + 18, hy), line, font=F_HEAD, fill=INK)
        hy += 33
    by = hy + 6
    for line in wrap(d, body, F_BODY, col_w - 36):
        d.text((cx + 18, by), line, font=F_BODY, fill=(58, 54, 46))
        by += 26

# --- footer ---
fy = gy0 + 3 * row_h + 6
d.line([32, fy, W - 32, fy], fill=RULE, width=2)
d.text((32, fy + 12),
       "Sources: Berkshire Hathaway / CNN / AP / WSJ / BBC / Al Jazeera digests, 3 Dec 2026.",
       font=F_FOOT, fill=MUTED)
d.text((32, fy + 38),
       "Drawn entirely in code \u2014 no AI-generated photo, no invented figures.",
       font=F_FOOT, fill=MUTED)

img.save("/home/hatch/workspace/muse/outputs/make_fun/2026-12-03/news-image/entry.png")
print("saved, size:", img.size)
