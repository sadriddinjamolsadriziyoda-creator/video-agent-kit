"""Yuqoridagi yorliqlar: bir xil balandlik, yumaloq burchak, logo ichida, soya bilan."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ImageFont.truetype("C:/Windows/Fonts/seguibl.ttf", 46)
H, PAD, GAP, ICON, SH = 92, 38, 18, 64, 14  # balandlik, ichki chekka, logo-matn oralig'i, logo, soya


def pill(text, bg, fg, icon=None):
    tw = FONT.getbbox(text)[2] - FONT.getbbox(text)[0]
    iw = (ICON + GAP) if icon else 0
    left = (H - ICON) // 2 if icon else PAD
    w = left + iw + tw + PAD
    img = Image.new("RGBA", (w + SH * 2, H + SH * 2), (0, 0, 0, 0))
    # soya
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((SH, SH + 5, SH + w, SH + H + 5), radius=H // 2, fill=(0, 0, 0, 110))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((SH, SH, SH + w, SH + H), radius=H // 2, fill=bg)
    x = SH + left
    if icon:
        ic = Image.open(icon).convert("RGBA").resize((ICON, ICON), Image.LANCZOS)
        m = Image.new("L", (ICON, ICON), 0)
        ImageDraw.Draw(m).ellipse((0, 0, ICON - 1, ICON - 1), fill=255)
        img.paste(ic, (x, SH + (H - ICON) // 2), m)
        x += ICON + GAP
    # matnni vertikal markazga
    bb = d.textbbox((0, 0), text, font=FONT)
    y = SH + (H - (bb[3] - bb[1])) // 2 - bb[1]
    d.text((x, y), text, font=FONT, fill=fg)
    return img


out = ROOT / "work"
pill("KECHA", (229, 57, 53, 255), (255, 255, 255, 255)).save(out / "label_kecha.png")
pill("BUGUN — RAOS BILAN", (41, 197, 246, 255), (6, 18, 31, 255),
     icon=ROOT / "brand" / "raos-icon.png").save(out / "label_bugun.png")
print("ok")
