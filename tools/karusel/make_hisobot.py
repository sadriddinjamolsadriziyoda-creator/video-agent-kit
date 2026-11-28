"""26.11 karusel: «Do‘konga bormasdan bugungi savdoni bilasizmi?» — 6 slayd, 1080x1350.
Faktlar manbasi: apps/bot/src/cron/alerts.cron.ts (kunlik hisobot 20:00 Asia/Tashkent),
apps/bot/src/services/formatter.ts (formatDailyReport maydonlari), report/stock/settings handlerlar."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
OUT.mkdir(exist_ok=True)
ICON = Path("D:/RAOS_REELS/navbat/brand/raos-icon.png")
F = "C:/Windows/Fonts/"
black = lambda s: ImageFont.truetype(F + "seguibl.ttf", s)
bold = lambda s: ImageFont.truetype(F + "segoeuib.ttf", s)
reg = lambda s: ImageFont.truetype(F + "segoeui.ttf", s)
sem = lambda s: ImageFont.truetype(F + "seguisb.ttf", s)

W, H = 1080, 1350
BG1, BG2 = (6, 18, 31), (11, 36, 58)
CYAN = (41, 197, 246)
WHITE = (255, 255, 255)
MUTED = (178, 196, 214)
CARD = (16, 38, 60)
RED = (229, 57, 53)
GREEN = (52, 199, 120)
TG = (33, 47, 63)          # Telegram dark bubble


def base(idx, total=6):
    img = Image.new("RGB", (W, H), BG1)
    d = ImageDraw.Draw(img)
    for y in range(H):  # vertikal gradient
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3)))
    # yuqori chap: logo + RAOS
    ic = Image.open(ICON).convert("RGBA").resize((64, 64), Image.LANCZOS)
    m = Image.new("L", (64, 64), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 63, 63), radius=16, fill=255)
    img.paste(ic, (72, 64), m)
    d.text((152, 70), "RAOS", font=black(40), fill=WHITE)
    # yuqori o‘ng: sahifa raqami
    t = f"{idx}/{total}"
    bb = d.textbbox((0, 0), t, font=sem(32))
    d.text((W - 72 - (bb[2] - bb[0]), 78), t, font=sem(32), fill=MUTED)
    return img, d


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textbbox((0, 0), test, font=font)[2] <= maxw:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, font, fill, maxw, lh):
    for line in wrap(d, text, font, maxw):
        d.text((x, y), line, font=font, fill=fill)
        y += lh
    return y


def swipe(d, label="Keyingi slayd"):
    f = sem(34)
    t = label + "  →"
    bb = d.textbbox((0, 0), t, font=f)
    d.text((W - 72 - (bb[2] - bb[0]), H - 110), t, font=f, fill=CYAN)


# ── 1. Hook ─────────────────────────────────────────────────────
img, d = base(1)
y = 300
for line, col in (("Do‘konga", WHITE), ("bormasdan", WHITE), ("bugungi savdoni", WHITE), ("bilasizmi?", CYAN)):
    d.text((72, y), line, font=black(112), fill=col)
    y += 132
y += 40
text_block(d, 72, y, "RAOS bilan har kuni soat 20:00 da telefoningizga shunday xabar keladi.",
           reg(46), MUTED, W - 144, 62)
swipe(d, "Ko‘rish")
img.save(OUT / "01-hook.png")

# ── 2. Muammo ───────────────────────────────────────────────────
img, d = base(2)
d.text((72, 210), "Kechqurun odatda", font=black(72), fill=WHITE)
d.text((72, 300), "shunday bo‘ladi:", font=black(72), fill=WHITE)


def bubble(y, text, right=False, col=CARD):
    f = reg(42)
    lines = wrap(d, text, f, 640)
    w = max(d.textbbox((0, 0), l, font=f)[2] for l in lines) + 64
    h = len(lines) * 58 + 40
    x0 = W - 72 - w if right else 72
    d.rounded_rectangle((x0, y, x0 + w, y + h), radius=34, fill=col)
    for k, l in enumerate(lines):
        d.text((x0 + 32, y + 18 + k * 58), l, font=f, fill=WHITE)
    return y + h + 28


y = 450
y = bubble(y, "Bugun qancha savdo bo‘ldi?", right=True, col=(30, 86, 124))
y = bubble(y, "Hozir, daftarni hisoblab aytaman...")
y = bubble(y, "Qaytarish bo‘ldimi? Qaysi tovar ko‘p ketdi?", right=True, col=(30, 86, 124))
y = bubble(y, "Bilmadim, ertaga qarayman.")
d.text((72, H - 190), "Do‘konda bo‘lmasangiz, savdo ko‘rinmaydi.", font=sem(40), fill=MUTED)
swipe(d)
img.save(OUT / "02-muammo.png")

# ── 3. Yechim: Telegram xabari (namuna) ─────────────────────────
img, d = base(3)
d.text((72, 190), "RAOS bilan — 20:00 da", font=black(64), fill=WHITE)
d.text((72, 272), "Telegram'ga keladi:", font=black(64), fill=CYAN)
x0, y0, x1 = 110, 400, W - 110
rows = [
    ("Kunlik hisobot — 26.11", black(40), WHITE, 64),
    ("Buyurtmalar", bold(36), CYAN, 50),
    ("Soni: 84 ta   ·   Jami: 6 420 000 so‘m", reg(34), WHITE, 46),
    ("Chegirma: 120 000 so‘m", reg(34), WHITE, 58),
    ("Qaytarishlar", bold(36), CYAN, 50),
    ("Soni: 2 ta   ·   Summa: 85 000 so‘m", reg(34), WHITE, 58),
    ("Sof daromad: 6 335 000 so‘m", black(40), GREEN, 64),
    ("To‘lov usullari", bold(36), CYAN, 50),
    ("Naqd: 3 100 000   ·   Karta: 3 320 000", reg(34), WHITE, 58),
    ("Top mahsulotlar", bold(36), CYAN, 50),
    ("1. Shampun 400 ml — 640 000", reg(34), WHITE, 46),
    ("2. Yuz kremi — 410 000", reg(34), WHITE, 46),
    ("3. Tish pastasi — 280 000", reg(34), WHITE, 46),
]
hgt = sum(r[3] for r in rows) + 60
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(shadow).rounded_rectangle((x0 + 6, y0 + 14, x1 + 6, y0 + hgt + 14), radius=40, fill=(0, 0, 0, 150))
img.paste(shadow.filter(ImageFilter.GaussianBlur(18)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(18)))
d = ImageDraw.Draw(img)
d.rounded_rectangle((x0, y0, x1, y0 + hgt), radius=40, fill=TG)
yy = y0 + 34
for t, f, c, lh in rows:
    d.text((x0 + 44, yy), t, font=f, fill=c)
    yy += lh
d.text((x0, y0 + hgt + 24), "Namuna. Raqamlar sizning do‘koningiz savdosidan olinadi.", font=reg(30), fill=MUTED)
swipe(d)
img.save(OUT / "03-hisobot.png")

# ── 4. Hisobotda nima bor ──────────────────────────────────────
img, d = base(4)
d.text((72, 200), "Hisobotda nima bor?", font=black(76), fill=WHITE)
items = [
    "Buyurtmalar soni va jami summa",
    "Berilgan chegirmalar",
    "Qaytarishlar soni va summasi",
    "Sof daromad",
    "To‘lov usullari: naqd, karta",
    "Eng ko‘p sotilgan mahsulotlar",
]
y = 360
for it in items:
    d.ellipse((72, y + 12, 116, y + 56), fill=CYAN)
    d.line([(83, y + 34), (92, y + 44), (106, y + 24)], fill=BG1, width=6, joint="curve")
    d.text((140, y), it, font=sem(48), fill=WHITE)
    y += 118
swipe(d)
img.save(OUT / "04-tarkib.png")

# ── 5. Kun davomida ham ────────────────────────────────────────
img, d = base(5)
d.text((72, 200), "Kun davomida ham", font=black(76), fill=WHITE)
d.text((72, 296), "Telegram bot xabar beradi:", font=sem(46), fill=MUTED)
cards = [
    ("/report", "istalgan payt bugungi savdoni ko‘rasiz"),
    ("Kam qolgan tovar", "tugab qolishidan oldin ogohlantiradi"),
    ("Muddati yaqin mahsulot", "o‘z vaqtida chegirmaga qo‘yasiz"),
    ("Shubhali qaytarish", "kassadagi qaytarishlar nazoratda"),
]
y = 390
for title, sub in cards:
    d.rounded_rectangle((72, y, W - 72, y + 160), radius=30, fill=CARD)
    d.rounded_rectangle((72, y, 84, y + 160), radius=6, fill=CYAN)
    d.text((116, y + 24), title, font=black(46), fill=WHITE)
    d.text((116, y + 90), sub, font=reg(38), fill=MUTED)
    y += 184
d.text((72, y + 10), "Bildirishnomalarni sozlamalarda yoqib-o‘chirasiz.", font=reg(34), fill=MUTED)
swipe(d)
img.save(OUT / "05-kun-davomida.png")

# ── 6. CTA ─────────────────────────────────────────────────────
img, d = base(6)


def center(t, y, f, c):
    bb = d.textbbox((0, 0), t, font=f)
    d.text(((W - (bb[2] - bb[0])) // 2 - bb[0], y), t, font=f, fill=c)


logo = Image.open(ICON).convert("RGBA").resize((200, 200), Image.LANCZOS)
m = Image.new("L", (200, 200), 0)
ImageDraw.Draw(m).rounded_rectangle((0, 0, 199, 199), radius=48, fill=255)
img.paste(logo, ((W - 200) // 2, 250), m)
center("RAOS", 480, black(100), WHITE)
center("Do‘konlar uchun kassa va ombor dasturi", 620, reg(42), MUTED)
d.rounded_rectangle(((W - 120) // 2, 710, (W + 120) // 2, 716), radius=3, fill=CYAN)


def pair(label, value, y):
    fl, fv = bold(44), black(62)
    bl, bv = d.textbbox((0, 0), label, font=fl), d.textbbox((0, 0), value, font=fv)
    wl, wv = bl[2] - bl[0], bv[2] - bv[0]
    x = (W - (wl + 18 + wv)) // 2
    d.text((x, y + 14), label, font=fl, fill=CYAN)
    d.text((x + wl + 18, y), value, font=fv, fill=WHITE)


pair("Tel:", "+998 91 777 66 09", 770)
pair("Sayt:", "raos.uz", 880)
fp = black(44)
lines = ["Havola va kontaktlar —", "post tavsifida  ↓"]
bw = max(d.textbbox((0, 0), t, font=fp)[2] for t in lines) + 90
bh = 60 * 2 + 50
x0, y0 = (W - bw) // 2, 1030
d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=36, fill=CYAN)
for k, t in enumerate(lines):
    center(t, y0 + 22 + k * 60, fp, BG1)
img.save(OUT / "06-cta.png")
print("ok", sorted(p.name for p in OUT.glob("*.png")))
