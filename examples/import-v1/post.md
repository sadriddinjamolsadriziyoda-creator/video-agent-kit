# RAOS reel — Tovar import (Excel), 28.11

- **Akkaunt:** @raos_tezcode · **Format:** Reel 9:16, 1080×1920, 25 s
- **JOYLANDI:** 28.11.2026 ~10:55 (Toshkent), Jamoliddin buyrug'i bilan («hozir qo'y»), Chrome orqali: https://www.instagram.com/reel/DgRjh5DBQwx/
  - kadr Original 9:16, muqova `cover.png`, opisaniya aynan `caption.txt`;
  - «ИИ-контент» belgisi yoqilgan, Facebook'ga ulashish o'chiq;
  - yuklash fayli `reel_upload.mp4` (9,3 MB, two-pass 2850k);
  - import tasdig'i bor (Jamoliddin aytdi);
  - story — telefondan (link stikeri raos.uz, utm_medium=story).
- **Fayllar:**
  - `reel.mp4` — video;
  - `cover.png` — muqova 1080×1920;
  - `cover_grid.jpg` — profil to'ridagi 3:4 qirqim;
  - `caption.txt` — opisaniya.
- **Muqovani Telegram'da HUJJAT (fayl) qilib yuboring.** Rasm qilib yuborilsa, Telegram siqadi.
- **Musiqa:** Mixkit «PlaceIt World 01» (id 724), Mixkit bepul litsenziyasi.
- **Diktor:** VoiceLab TTS (Lison v2), erkak ovoz «Javohir», sun'iy ovoz. Har gap o'z kayfiyati bilan:
  - «Hammasini qo'lda yozasizmi?» — xafa;
  - Excel — sokin;
  - yuklash — xursand;
  - natija — jo'shqin;
  - yordam — sokin;
  - CTA — jo'shqin.
- **AI belgisi:** kadrlarda AI tasvir yo'q. Diktor TTS, belgi bo'yicha qaror 26.11 reelidagi bilan bir xil bo'ladi.
- **Yig'ildi:** Content-agent quvuri orqali (spec: `hermes/work/2026-11-26/raos-import/spec.json`).

26.11 reeli bilan bir uslubda: haqiqiy ekran ko'rinishi, 20–25 s, muqova va opisaniya Sardorning 26.11 talablari bo'yicha.

## Hook va CTA
- **Hook (1-kadr):** «Yangi tovar keldi. Hammasini qo'lda yozasizmi?»
- **CTA (oxirgi kadr):** yirik RAOS logosi → «Demo uchun ariza qoldiring» → raos.uz

## Muqova
- **Fon:** videodagi Excel oynasi («Import shablon» varag'i), biroz xiralashtirilgan.
- **Sarlavha:** «TOVARLARNI EXCEL'DAN BIR MARTADA KIRITING». U markazda turadi, «KIRITING» RAOS ko'k rangida.
- **Logo:** pastda kichik RAOS logosi. Domen yozilmagan.
- **3:4 to'r:** sarlavha va logo 3:4 qirqimda to'liq ko'rinadi.

## Opisaniya
Do'konga yangi partiya keldi: 260 ta tovar. Har birini nomi, barkodi, narxi bilan qo'lda kiritsangiz, soatlab vaqt ketadi.
RAOS'da shablonni yuklab olasiz, tovarlarni Excel'ga yozasiz va faylni «Mahsulot import» sahifasiga tashlaysiz. Yangi tovarlar yaratiladi, borlari SKU yoki barkod bo'yicha yangilanadi. Kerak bo'lsa, jamoamiz yordam beradi.
Videodagi raqamlar namuna.
Demo uchun ariza: raos.uz

#raos #ombor #dokon #biznes #toshkent

Raqamlar videodagi bilan bir xil: 248 ta yaratildi + 12 ta yangilandi = 260 ta. Omborga qoldiq tushishi haqida gap yo'q: import tovar kartasini yaratadi, qoldiq qo'shmaydi.

## Sahnalar (25 s)
1. **0–5 s:** hook.
2. **5–9 s:** Excel oynasi. «Import shablon» varag'i to'ladi. Ustunlar shablondan aynan: Nomi, SKU, Barkod, Narx (so'm), Tannarx…
3. **9–13 s:** brauzerda app.raos.uz/catalog/import sahifasi:
   - fayl sudrab tashlanadi;
   - «Import qilish» bosiladi;
   - «Import qilinmoqda...» chiqadi.
4. **13–17.5 s:** «Import natijalari»: 248 ta yaratildi, 12 ta yangilandi. Pastda «Import muvaffaqiyatli: …» xabari.
5. **17.5–20.5 s:** «Kerak bo'lsa — jamoamiz yordam beradi».
6. **20.5–25 s:** logo va CTA.

## Fakt manbalari (kod, Pos-cosmetics origin/main c562f5c6)
- **Sahifa:** `apps/web/src/app/(admin)/catalog/import/page.tsx`. Matnlar `apps/web/src/i18n/locales/uz.json` (`import.*`, `toast.importSuccess`) dan aynan olingan:
  - «Mahsulot import»;
  - «1-qadam: Shablonni yuklab oling»;
  - «2-qadam: Faylni yuklang»;
  - «XLSX yoki CSV formatda, maksimum 15 MB»;
  - «Import qilish»;
  - «Import natijalari»;
  - «{n} ta yaratildi / yangilandi».
- **Shablon:** `apps/api/src/catalog/import-export/product-import.service.ts`. Varaq «Import shablon», ustunlar shu yerdan.
- **Yangilash mantig'i:** `packages/catalog-import/src/engine.ts`. Mavjud tovar SKU yoki barkod bo'yicha topiladi.
- **Panel manzili:** app.raos.uz (`apps/api` APP_BASE_URL).
- **Yordam:** landing «Jamoamiz yordam beradi».

## Mirzayev tasdig'i
Bitta xabarda, 26.11 bilan birga (`hisobot-v4/post.md`, 5-band).

## Sardorga xabar (Jamoliddin yuboradi)
Sardor aka, 28.11 reeli (tovar import) tayyor, ko'rib chiqing.

- **Uzunlik va uslub:** 25 s, 26.11 bilan bir uslubda (haqiqiy ekran).
- **Ovoz:** kayfiyat bilan: savolda xafa, natijada xursand.
- **Kadrlar:** Excel shablon → app.raos.uz'da «Mahsulot import» → natija.
- **Muqova:** 1080×1920, fayl qilib yubordim.
- **Opisaniya:** voqeadan boshlanadi.
- **Raqamlar:** namuna.
