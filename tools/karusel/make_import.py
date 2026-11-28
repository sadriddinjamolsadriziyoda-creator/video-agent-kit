"""28.11 karusel: «Yangi tovar keldi — hammasini qo‘lda yozasizmi?» — 6 slayd, 1080x1350.
Faktlar: apps/api/src/catalog/import-export/product-import.service.ts (shablon ustunlari),
product-import.controller.ts (XLSX/CSV import, natija: yaratildi/yangilandi/o‘tkazildi),
apps/web/src/i18n/locales/uz.json "import" (Katalog → Import, 1-qadam shablon, 2-qadam fayl).
Import mahsulot kartasini yaratadi, qoldiqni emas — qoldiq haqida da'vo yo'q."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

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
CYAN, WHITE, MUTED = (41, 197, 246), (255, 255, 255), (178, 196, 214)
CARD, GREEN, RED, AMBER = (16, 38, 60), (52, 199, 120), (229, 57, 53), (245, 166, 35)
XL_HEAD, XL_ROW, XL_LINE = (33, 115, 70), (245, 248, 250), (210, 218, 226)


def base(idx, total=6):
    img = Image.new("RGB", (W, H), BG1)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3)))
    ic = Image.open(ICON).convert("RGBA").resize((64, 64), Image.LANCZOS)
    m = Image.new("L", (64, 64), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 63, 63), radius=16, fill=255)
    img.paste(ic, (72, 64), m)
    d.text((152, 70), "RAOS", font=black(40), fill=WHITE)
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


def swipe(d, label="Keyingi slayd"):
    t = label + "  →"
    bb = d.textbbox((0, 0), t, font=sem(34))
    d.text((W - 72 - (bb[2] - bb[0]), H - 110), t, font=sem(34), fill=CYAN)


def center(d, t, y, f, c):
    bb = d.textbbox((0, 0), t, font=f)
    d.text(((W - (bb[2] - bb[0])) // 2 - bb[0], y), t, font=f, fill=c)


def check(d, x, y, col=CYAN):
    d.ellipse((x, y, x + 44, y + 44), fill=col)
    d.line([(x + 11, y + 22), (x + 20, y + 32), (x + 34, y + 12)], fill=BG1, width=6, joint="curve")


def cross(d, x, y):
    d.ellipse((x, y, x + 44, y + 44), fill=RED)
    d.line([(x + 14, y + 14), (x + 30, y + 30)], fill=WHITE, width=6)
    d.line([(x + 30, y + 14), (x + 14, y + 30)], fill=WHITE, width=6)


# ── 1. Hook ─────────────────────────────────────────────────────
img, d = base(1)
y = 290
for line, col in (("Yangi tovar keldi —", WHITE), ("hammasini", WHITE), ("qo‘lda", CYAN), ("yozasizmi?", CYAN)):
    d.text((72, y), line, font=black(104 if line != "Yangi tovar keldi —" else 84), fill=col)
    y += 128
y += 40
for line in wrap(d, "RAOS’da yuzlab mahsulotni bitta Excel fayl bilan kiritasiz.", reg(46), W - 144):
    d.text((72, y), line, font=reg(46), fill=MUTED)
    y += 62
swipe(d, "Qanday?")
img.save(OUT / "01-hook.png")

# ── 2. Muammo ───────────────────────────────────────────────────
img, d = base(2)
d.text((72, 210), "Qo‘lda kiritsangiz:", font=black(76), fill=WHITE)
items = [
    "Har bir tovar bittalab yoziladi",
    "Narxda xato — kassada boshqa summa",
    "Barkod yo‘q — kassir qidirib yuradi",
    "Soatlab vaqt ketadi",
]
y = 380
for it in items:
    cross(d, 72, y + 8)
    for k, line in enumerate(wrap(d, it, sem(46), W - 230)):
        d.text((140, y + k * 58), line, font=sem(46), fill=WHITE)
    y += 150
swipe(d)
img.save(OUT / "02-muammo.png")

# ── 3. 1-qadam: shablon ────────────────────────────────────────
img, d = base(3)
d.text((72, 190), "1-qadam", font=black(56), fill=CYAN)
d.text((72, 262), "Shablonni yuklab oling", font=black(66), fill=WHITE)
d.text((72, 352), "Veb-panel: Katalog → Import", font=sem(40), fill=MUTED)
cols = [("Nomi", 250), ("Barkod", 200), ("Narx", 140), ("Tannarx", 150), ("Min zaxira", 196)]
rows = [
    ("Shampun 400 ml", "4780012345671", "32 000", "24 000", "10"),
    ("Yuz kremi 50 ml", "4780012345688", "45 000", "33 000", "5"),
    ("Tish pastasi", "4780012345695", "14 000", "10 500", "20"),
    ("Sovun 90 g", "4780012345701", "6 000", "4 200", "30"),
]
x0, y0 = 72, 460
tw = sum(w for _, w in cols)
d.rounded_rectangle((x0 - 2, y0 - 2, x0 + tw + 2, y0 + 70 * (len(rows) + 1) + 2), radius=18, fill=XL_LINE)
d.rounded_rectangle((x0, y0, x0 + tw, y0 + 70), radius=16, fill=XL_HEAD)
d.rectangle((x0, y0 + 40, x0 + tw, y0 + 70), fill=XL_HEAD)
x = x0
for name, w in cols:
    d.text((x + 14, y0 + 18), name, font=bold(30), fill=WHITE)
    x += w
for r, row in enumerate(rows):
    yy = y0 + 70 * (r + 1)
    last = r == len(rows) - 1
    if last:
        d.rounded_rectangle((x0, yy, x0 + tw, yy + 70), radius=16, fill=XL_ROW)
        d.rectangle((x0, yy, x0 + tw, yy + 30), fill=XL_ROW)
    else:
        d.rectangle((x0, yy, x0 + tw, yy + 70), fill=XL_ROW)
    d.line([(x0, yy), (x0 + tw, yy)], fill=XL_LINE, width=2)
    x = x0
    for (name, w), val in zip(cols, row):
        f = reg(26) if name == "Barkod" else reg(29)
        d.text((x + 14, yy + 20), val, font=f, fill=(30, 40, 50))
        x += w
x = x0
for _, w in cols[:-1]:
    x += w
    d.line([(x, y0 + 70), (x, y0 + 70 * (len(rows) + 1) - 4)], fill=XL_LINE, width=2)
d.text((72, y0 + 70 * (len(rows) + 1) + 30), "Shablonda yana: SKU, o‘lchov birligi, kategoriya.", font=reg(36), fill=MUTED)
d.text((72, y0 + 70 * (len(rows) + 1) + 82), "Namuna ma’lumotlar.", font=reg(30), fill=MUTED)
swipe(d)
img.save(OUT / "03-shablon.png")

# ── 4. 2-qadam: yuklash + natija ───────────────────────────────
img, d = base(4)
d.text((72, 190), "2-qadam", font=black(56), fill=CYAN)
d.text((72, 262), "Faylni yuklang", font=black(66), fill=WHITE)
# drop zone
zx0, zy0, zx1, zy1 = 72, 400, W - 72, 640
for k in range(zx0, zx1, 28):  # punktir chegaralar
    d.line([(k, zy0), (min(k + 14, zx1), zy0)], fill=CYAN, width=4)
    d.line([(k, zy1), (min(k + 14, zx1), zy1)], fill=CYAN, width=4)
for k in range(zy0, zy1, 28):
    d.line([(zx0, k), (zx0, min(k + 14, zy1))], fill=CYAN, width=4)
    d.line([(zx1, k), (zx1, min(k + 14, zy1))], fill=CYAN, width=4)
d.rounded_rectangle((W // 2 - 60, 440, W // 2 + 60, 540), radius=14, fill=XL_HEAD)
center(d, "XLSX", 470, bold(34), WHITE)
center(d, "XLSX yoki CSV fayl", 562, sem(38), WHITE)
# natija kartasi
cy = 700
d.rounded_rectangle((72, cy, W - 72, cy + 430), radius=34, fill=CARD)
d.text((116, cy + 36), "Import natijalari", font=black(48), fill=WHITE)
res = [("Yaratildi", "248 ta", GREEN), ("Yangilandi", "12 ta", CYAN), ("O‘tkazib yuborildi", "0 ta", MUTED), ("Xato", "0 ta", MUTED)]
yy = cy + 130
for label, val, col in res:
    d.text((116, yy), label, font=sem(40), fill=MUTED)
    bb = d.textbbox((0, 0), val, font=black(44))
    d.text((W - 116 - (bb[2] - bb[0]), yy - 4), val, font=black(44), fill=col)
    yy += 68
d.text((72, cy + 450), "Namuna. Xato bo‘lsa, xatolar ro‘yxati chiqadi.", font=reg(30), fill=MUTED)
swipe(d)
img.save(OUT / "04-yuklash.png")

# ── 5. Nima beradi ─────────────────────────────────────────────
img, d = base(5)
d.text((72, 200), "Natijada:", font=black(76), fill=WHITE)
gains = [
    ("Barkod bilan", "kassada skanerlaysiz, qidirmaysiz"),
    ("Narx va tannarx", "bir joyda, foyda hisobi uchun tayyor"),
    ("Min zaxira", "tovar kamayganda ogohlantirish oladi"),
    ("Mavjud tovar", "qayta yuklasangiz yangilanadi"),
]
y = 340
for title, sub in gains:
    d.rounded_rectangle((72, y, W - 72, y + 160), radius=30, fill=CARD)
    check(d, 108, y + 56)
    d.text((176, y + 26), title, font=black(46), fill=WHITE)
    d.text((176, y + 92), sub, font=reg(38), fill=MUTED)
    y += 184
swipe(d)
img.save(OUT / "05-natija.png")

# ── 6. CTA ─────────────────────────────────────────────────────
img, d = base(6)
logo = Image.open(ICON).convert("RGBA").resize((200, 200), Image.LANCZOS)
m = Image.new("L", (200, 200), 0)
ImageDraw.Draw(m).rounded_rectangle((0, 0, 199, 199), radius=48, fill=255)
img.paste(logo, ((W - 200) // 2, 250), m)
center(d, "RAOS", 480, black(100), WHITE)
center(d, "Do‘konlar uchun kassa va ombor dasturi", 620, reg(42), MUTED)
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
x0, y0 = (W - bw) // 2, 1030
d.rounded_rectangle((x0, y0, x0 + bw, y0 + 170), radius=36, fill=CYAN)
for k, t in enumerate(lines):
    center(d, t, y0 + 22 + k * 60, fp, BG1)
img.save(OUT / "06-cta.png")

ims = [Image.open(OUT / n).resize((360, 450)) for n in
       ["01-hook.png", "02-muammo.png", "03-shablon.png", "04-yuklash.png", "05-natija.png", "06-cta.png"]]
s = Image.new("RGB", (360 * 3 + 20, 450 * 2 + 10), (40, 40, 40))
for i, im in enumerate(ims):
    s.paste(im, ((i % 3) * 370, (i // 3) * 460))
s.save(OUT / "_preview.png")
print("ok")
