"""End-card: logo, RAOS, kontaktlar (raos.uz saytidan), «post tavsifida» chaqirig'i. 1080x1920 shaffof PNG."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
F = "C:/Windows/Fonts/"
black = lambda s: ImageFont.truetype(F + "seguibl.ttf", s)
bold = lambda s: ImageFont.truetype(F + "segoeuib.ttf", s)
reg = lambda s: ImageFont.truetype(F + "segoeui.ttf", s)
W, H = 1080, 1920
CYAN, DARK, WHITE = (41, 197, 246, 255), (6, 18, 31, 255), (255, 255, 255, 255)
MUTED = (255, 255, 255, 200)

img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(img)


def center(text, y, font, fill):
    bb = d.textbbox((0, 0), text, font=font)
    d.text(((W - (bb[2] - bb[0])) // 2 - bb[0], y - bb[1]), text, font=font, fill=fill)
    return bb[3] - bb[1]


def pair(label, value, y, fl, fv, gap=18):
    """Ikki rangli qator: «label» cyan, «value» oq — birga markazda."""
    bl, bv = d.textbbox((0, 0), label, font=fl), d.textbbox((0, 0), value, font=fv)
    wl, wv = bl[2] - bl[0], bv[2] - bv[0]
    x = (W - (wl + gap + wv)) // 2
    hv = bv[3] - bv[1]
    d.text((x - bl[0], y + (hv - (bl[3] - bl[1])) // 2 - bl[1]), label, font=fl, fill=CYAN)
    d.text((x + wl + gap - bv[0], y - bv[1]), value, font=fv, fill=WHITE)


logo = Image.open(ROOT / "brand" / "raos-icon.png").convert("RGBA").resize((220, 220), Image.LANCZOS)
img.paste(logo, ((W - 220) // 2, 360), logo)
center("RAOS", 610, black(104), WHITE)
center("Do‘konlar uchun kassa va ombor dasturi", 750, reg(42), MUTED)

# ajratuvchi chiziq
d.rounded_rectangle(((W - 120) // 2, 840, (W + 120) // 2, 846), radius=3, fill=CYAN)

pair("Tel:", "+998 91 777 66 09", 910, bold(46), black(66))
pair("Sayt:", "raos.uz", 1030, bold(46), black(66))

# chaqiruv pill (2 qator)
fp = black(46)
lines = ["Havola va kontaktlar —", "post tavsifida  ↓"]
lh = 62
bw = max(d.textbbox((0, 0), t, font=fp)[2] for t in lines) + 90
bh = lh * len(lines) + 50
x0, y0 = (W - bw) // 2, 1190
d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=36, fill=CYAN)
for k, t in enumerate(lines):
    center(t, y0 + 25 + k * lh, fp, DARK)

img.save(ROOT / "work" / "endcard.png")
print("ok", bw, bh)
