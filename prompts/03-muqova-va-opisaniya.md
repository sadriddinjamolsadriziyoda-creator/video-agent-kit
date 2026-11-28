# Muqova va opisaniya

## Muqova
spec'dagi `muqova`:
```json
"muqova": {
  "bg": "rs_<nom>_cover_bg.png",
  "title": "Tovarlarni<br>Excel'dan<br>bir martada<br>*kiriting*",
  "sub": "",
  "center": true,
  "logo": "raos-mark.png",
  "wordmark": "RAOS"
}
```
- `bg`: videodagi eng tanish kadr (masalan, Excel oynasi yoki qulf ekrani). Uni `promo-reels/public/` ga PNG qilib saqla.
- `title`: hookning qisqa varianti, 3–4 qator. Urg'u so'z `*...*` ichida va ko'k rangda chiqadi.
- Domen yozilmaydi, pastda kichik belgi + «RAOS» turadi.
- Tekshiruv: `cover_grid.jpg` da sarlavha va logo to'liq ko'rinadi (3:4).

Qo'lda yasash:
```bash
cd ~/Desktop/promo-reels
python tools/cover.py --center --wordmark RAOS --bg public/<fon>.png --logo public/raos-mark.png \
  --title "Do'konga<br>bormasdan<br>savdoni<br>*bilasizmi?*" --accent "#24D4F4" --out covers/<nom>.png
```

## Opisaniya
Shablon:
```
<Voqea: egasi qayerda, nima bo'ldi, og'riq. 1–2 gap.>
<RAOS bilan nima o'zgaradi: aniq qadamlar, koddagi so'zlar bilan. 1–2 gap.>
Videodagi raqamlar namuna.
Demo uchun ariza: raos.uz

#raos #<mavzu> #dokon #biznes #toshkent
```

Namuna (28.11, import):
```
Do'konga yangi partiya keldi: 260 ta tovar. Har birini nomi, barkodi, narxi bilan qo'lda kiritsangiz, soatlab vaqt ketadi.
RAOS'da shablonni yuklab olasiz, tovarlarni Excel'ga yozasiz va faylni «Mahsulot import» sahifasiga tashlaysiz. Yangi tovarlar yaratiladi, borlari SKU yoki barkod bo'yicha yangilanadi. Kerak bo'lsa, jamoamiz yordam beradi.
Videodagi raqamlar namuna.
Demo uchun ariza: raos.uz

#raos #ombor #dokon #biznes #toshkent
```

Tekshir:
- [ ] Faqat o'zbek lotin. Apostrof `'`, qo'shtirnoq «».
- [ ] Raqamlar videodagi bilan bir xil.
- [ ] «Ilova havolasi profilda» yo'q, telefon raqami yo'q.
- [ ] Raqib nomi, narx, «bepul» va'dasi (tasdiqsiz) yo'q.
