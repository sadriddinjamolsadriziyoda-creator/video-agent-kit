# RAOS reel — Kunlik hisobot 20:00 (v4, Sardor 26.11 izohlari bo'yicha)

- **Akkaunt:** @raos_tezcode · **Format:** Reel 9:16, 1080×1920, 25 s
- **Joylash:** 27.11.2026, 19:30 (Toshkent, Sardor). «AI info» belgisi yoqiladi, story'ga ulashiladi, joylangandan keyin hech narsa o'zgartirilmaydi.
- **JOYLANDI:** 27.11.2026 ~14:20 (Toshkent), Jamoliddin buyrug'i bilan, Chrome orqali: https://www.instagram.com/reel/DgPV9S6h4HX/
  - kadr Original 9:16, muqova `cover.png`, opisaniya aynan `caption.txt`;
  - «ИИ-контент» belgisi yoqilgan, Facebook'ga ulashish o'chiq.
  - Qilinmagan: story'ga ulashish (telefondan qilinadi). Bio'da ilova havolasi hali yo'q, opisaniyada esa «Ilova havolasi profilda» deyilgan.
- **Fayllar:**
  - `reel.mp4` — video;
  - `cover.png` — muqova 1080×1920;
  - `cover_grid.jpg` — profil to'ridagi 3:4 qirqim;
  - `caption.txt` — opisaniya.
- **Muqovani Telegram'da HUJJAT (fayl) qilib yuboring.** Rasm qilib yuborilsa, Telegram uni 540×675 ga siqadi.
- **Musiqa:** Mixkit «It's Love» (id 834), Mixkit bepul litsenziyasi.
- **Diktor:** VoiceLab TTS (Lison v2), erkak ovoz «Javohir», sun'iy ovoz. Har gap o'z kayfiyati bilan:
  - hook — xafa/xavotirli;
  - hisobot keladi — xursand;
  - bo'limlar — jo'shqin;
  - menyu — xursand;
  - kam qoldiq — sokin;
  - CTA — jo'shqin.
- **AI belgisi:** kadrlarda AI tasvir yo'q. Diktor ovozi esa TTS, ya'ni sun'iy. Belgi qo'yish-qo'ymaslikni Sardor hal qiladi.

## Muqova (Sardor 26.11 08:35 izohi bo'yicha qayta)
- **O'lcham:** 1080×1920.
- **Fon:** videodagi telefon kadri, biroz xiralashtirilgan. Qulf ekranida 20:00 va RAOS'dan kelgan «Kunlik hisobot» xabari ko'rinadi.
- **Sarlavha:** o'sha, «DO'KONGA BORMASDAN SAVDONI BILASIZMI?». U markazda turadi, «BILASIZMI?» RAOS ko'k rangida (#24D4F4).
- **Logo:** pastda kichik RAOS logosi (belgi + «RAOS»). Domen yozilmagan.
- **3:4 to'r:** sarlavha ham, logo ham 3:4 qirqimda to'liq ko'rinadi (`cover_grid.jpg`).

## Opisaniya (Sardor namunasi asosida)
Kechqurun 20:00. Do'kondan uzoqdasiz, telefonga xabar keldi: bugun 46 ta savdo, 2 ta qaytarish, kassada qancha naqd, qancha terminal, hammasi bitta xabarda.
RAOS hisobotni o'zi Telegram'ga yuboradi. Kun davomida menyudan bir bosishda ko'rasiz, tovar kam qolsa ogohlantiradi.
Videodagi raqamlar namuna.
Demo uchun ariza: raos.uz
Ilova havolasi profilda.

#raos #kassa #dokon #biznes #toshkent

«Ilova havolasi profilda» qatori WorkControl topshirig'i bo'yicha qo'shildi (26.11). Joylashdan oldin bio'da ilova havolasi turganini tekshiring.

**27.11 tuzatish (Sardor topshirig'i):** RAOS ilovasi hozircha yo'q.
- Bio'ga /app havolasi qo'yilmaydi.
- Joylangan reel opisaniyasi o'zgartirilmaydi, chunki joylangandan keyin hech narsa o'zgarmaydi.
- Keyingi opisaniyalarda «Ilova havolasi profilda» yozilmaydi.
- Story link stikeri: `https://raos.uz/?utm_source=instagram&utm_medium=story`, 200 OK.

Opisaniyadagi raqamlar videodagi hisobot bilan bir xil: 46 ta buyurtma, 2 ta qaytarish, CASH va TERMINAL.

## Hook va CTA
- **Hook (1-kadr):** «Do'konga bormasdan bugungi savdoni bilasizmi?»
- **CTA (oxirgi kadr):** yirik RAOS logosi → «Demo uchun ariza qoldiring» → raos.uz

**26.11 18:55:** menyu kadridagi hisobot sanasi 25.11 → 26.11 (videoning qolgan qismi o'zgarmagan). Eski fayl zaxirada: `hermes/work/2026-11-26/raos-v4/reel_25.11menu_backup.mp4`.

## Sahnalar (25 s)
1. **0–4.5 s:** hook.
2. **4.5–9 s:** qulf ekrani, 19:59 → 20:00, Telegram bildirishnomasi keladi.
3. **9–14 s:** chatdagi kunlik hisobot. Bo'limlar diktor aytgan paytda yonadi.
4. **14–17.5 s:** «Menyu» tugmasi va bot buyruqlari.
5. **17.5–20.5 s:** kam qoldiq ogohlantirishi.
6. **20.5–25 s:** logo va CTA.

## Fakt manbalari (kod, Pos-cosmetics origin/main c562f5c6)
- **20:00 hisobot:** `apps/bot/src/cron/alerts.cron.ts` — `'0 20 * * *'`, Asia/Tashkent, `settings.dailyReport`.
- **Hisobot matni:** `apps/bot/src/services/formatter.ts` → `formatDailyReport`.
- **Menyu:** `apps/bot/src/bot.ts` → `setMyCommands`. Videodagi 8 qator tavsiflar aynan koddan.
- **Kam qoldiq:** `alerts.cron.ts` (har soat, `settings.lowStock`) + `formatLowStockAlert`.

## Mirzayevga tasdiq xabari
**Holat: TASDIQLANDI.** Mirzayev 26.11 soat 21:08 da (Toshkent) WorkControl 7403bbcf izohida yozdi. Bot menyusi, 20:00 kunlik hisobot (sozlamada yoqilganlarga) va har soatlik kam qoldiq ogohlantirishi RAOS'da bor, owner videoni ko'rib tasdiqladi: «Joylashga ruxsat». Bot nomi (4-band) izohda alohida tilga olinmagan. Yangi joylash vaqtini Sardor belgilaydi: 27.11 19:30.

Avvalgi matn (5 band, import bilan):
Assalomu alaykum, Abdulaziz aka. Instagram reellari uchun RAOS'dagi funksiyalarni tasdiqlab bering: kodda bor, prod'da ham shunday ishlayaptimi?

1. Bot menyusida («Menyu» tugmasi) shu buyruqlar bor:
   - Botni ishga tushirish / Hisobni bog'lash
   - Bugungi savdo hisoboti
   - Joriy kun savdo statistikasi
   - Barcode bo'yicha stok tekshirish
   - Telefon bo'yicha mijoz qarzi
   - Aktiv smenalar holati
   - Kam qolgan mahsulotlar
   - Muddati yaqin mahsulotlar
2. «Kam qolgan mahsulotlar» ogohlantirishi har soatda tekshiriladi. Sozlamada «Kam qoldiq» yoqilgan bo'lsa, egaga keladi.
3. Kunlik hisobot har kuni 20:00 da (Toshkent) keladi, agar «Kunlik hisobot» yoqilgan bo'lsa.
4. Bot Telegram'da «RAOS» nomi bilan ko'rinadimi (@raos_store_bot)?
5. (28.11 uchun) Web paneldagi «Mahsulot import» (app.raos.uz/catalog/import) ishlaydi: XLSX/CSV yuklanadi, yangi tovarlar yaratiladi, mavjudlari SKU yoki barkod bo'yicha yangilanadi.

Javob «ha» yoki «yo'q, …» bo'lsa yetarli.

## Sardorga xabar (Jamoliddin yuboradi)
Sardor aka, 26.11 muqova va opisaniya tuzatildi.

- **Muqova:** 1080×1920, fayl qilib yubordim. Fonda telefon, 20:00 va hisobot xabari biroz xira ko'rinadi. Sarlavha markazda, «bilasizmi?» RAOS ko'k rangida, pastda kichik RAOS logosi, domen yo'q. 3:4 to'rda ham to'liq ko'rinadi.
- **Opisaniya:** sizning namunangiz bo'yicha, voqeadan boshlanadi.
- **Ovoz:** yangi diktor, kayfiyat bilan: muammo joyida xavotirli, yechimda xursand. Video 25 s.
- **Mirzayev:** tasdig'ini oldim / kutyapman: …
- **Savol:** diktor ovozi sun'iy (TTS). «AI info» belgisini qo'yamizmi?
