# RAOS reel — «RAOS'ga qanday ulanasiz?» (ro'yxatdan o'tish + afzalliklar) · PROMPT v1

> **Holat:** reja (prompt). Jamoliddin tasdiqlagach quriladi. ⚠️ belgili faktlarni Mirzayev tasdiqlashi kerak.
> Davomi: bonus film («RAOS'ga qanday kiriladi?») login'dan boshlaydi, bu video esa undan oldingi qadamni ko'rsatadi: login qanday olinadi.

## Prompt (motion uchun)

9:16, 1080×1920, 30 fps, ~38 s Instagram reel. Akkaunt: @raos_tezcode.

Uslub bonus film bilan bir xil (KitFilm), ikkalasi bitta seriya bo'lib ko'rinadi:
- **Kadr:** to'q ko'k fon (#0A0F1C → #0E1530), ustida raos.uz brauzer oynasi 3D diagonal rakursda turadi.
- **Kamera:** kursor ortidan kechikib yuradi va bosiladigan joyga yaqinlashadi.
- **Rang:** bitta urg'u rangi, RAOS ko'ki #24D4F4. Fokus kadrdan kadrga shu rang bilan o'tadi: tugma → forma maydoni → «Rahmat!» belgisi → afzallik kartalari → logo.
- **Shrift va ikonkalar:** shrift Montserrat (sarlavha 800). Ikonkalar faqat chiziqli (lucide), emoji yo'q.
- **Sifat:** don va siljiydigan naqsh yo'q, `grain: false`, `sifat: "yuqori"`.
- **Sahifalar:** hamma sahifa raos.uz kodidan chiziladi, ya'ni Header, RegistrationForm va «Rahmat!» oynasi. Formadagi namuna qiymatlar saytdagi placeholder'lardan olinadi va kadrda **NAMUNA** belgisi turadi.
- **Final:** bonus film oxiri bilan bir xil. Sayt diagonal chiqadi, kamera sarlavhadagi RAOS belgisiga kirib to'g'rilanadi, sayt eriydi va CTA chiqadi: logo → «RAOS» → «Demo uchun ariza qoldiring» → raos.uz.

## Sahnalar (beat map)

| # | Vaqt | Kadr | Yuqori sarlavha | Diktor (kayfiyat) |
|---|---|---|---|---|
| 1 | 0–3.5 s | Hook. Katta matn qatorma-qator ko'tariladi, tagida ko'k chiziq | «RAOS'ga qanday **ulanasiz?**» · «3 qadam» | Raosga qanday ulanasiz? Uch qadam, xolos! (jo'shqin) |
| 2 | 3.5–9 s | raos.uz bosh sahifasi. Kamera o'ng yuqoridagi ko'k «Ariza qoldirish» tugmasiga boradi, kursor bosadi. Hero'dagi «Ariza qoldirish →» tugmasi ham bir marta yonib o'chadi: «istalgan tugma» | 1-qadam · «Ariza qoldirish» tugmasini bosing | Raos nuqta uz saytida «Ariza qoldirish» tugmasini bosing. (sokin) |
| 3 | 9–17 s | Forma «Demo va pilot uchun ariza». Maydonlar ketma-ket ko'k halqa bilan to'ladi: Do'kon turi → Kosmetika; Do'kon nomi; Filiallar soni → 2; Ismingiz; Telefon +998 90 123 45 67; Telegram @username. Keyin «Ariza qoldirish» → «Yuborilmoqda...». NAMUNA belgisi | 2-qadam · Formani to'ldiring | Do'kon turi, nomi, ismingiz va telefoningizni yozing. (sokin) |
| 4 | 17–23 s | «Rahmat!» oynasi (saytdagi). Ko'k belgi chiziladi, 3 qadam ketma-ket yonadi: bog'lanamiz → do'koningizni sozlaymiz → savdoni boshlaysiz | 3-qadam · Jamoa bog'lanadi | Jamoamiz siz bilan bog'lanadi, do'koningizni sozlab, login va parol beradi. (xursand) |
| 5 | 23–26 s | Brauzer chetga suriladi, Telegram chat pufagi chiqadi: @raos_support ⚠️ | Yoki Telegram'da yozing | Savolingiz bo'lsa, Telegramda raos support'ga yozing. (sokin) |
| 6 | 26–33 s | «NIMAGA HOZIR?» — 4 karta, har biri diktor aytganda yonadi (bonus filmdagi ADV kartalari kabi, ikonkali) | — | Birinchi oy bepul, karta kerak emas. Tovarlarni kiritishga jamoamiz yordam beradi. (jo'shqin) |
| 7 | 33–38 s | Final: sayt → logo → CTA | — | Demo uchun raos nuqta uz saytida ariza qoldiring. (tayyor klip, 26.11 reelidan) |

### 6-sahna kartalari
1. **Pilot: birinchi oy bepul** — saytda: «Pilot: birinchi oy bepul», «30 kun bepul». ⚠️
2. **Karta kerak emas** — saytda: «Karta kerak emas». ⚠️
3. **Tovarlarni kiritishga yordam beramiz** (Excel yoki shtrix-kod) — saytda: «Tovarlarni kiriting… Jamoamiz yordam beradi». ⚠️
4. **Kassada, telefonda, planshetda ishlaydi** — saytda: «Kassada, telefonda, planshetda». FAQ'da: «Kassir ilovasi (Android) va Egasi ilovasi (iOS + Android)».

Bonus filmda bo'lgan afzalliklar (offline, 3 til, Telegram hisobot) bu yerda **takrorlanmaydi**.

## Ataylab qo'yilmaydigan narsalar
- **Vaqt va'dalari:** «30 daqiqada bog'lanamiz», «15 daqiqada / 2 daqiqada sozlaymiz». Saytda turli joyda turlicha yozilgan, tasdiqsiz qo'ymaymiz.
- **Narxlar** (249 000 va boshqalar), **AI tahlil**, **fiskal modul** («davlat reyestri jarayonida»), raqobatchilar va integratsiya brendlari.
- **Telefon raqamlari:** bitta CTA qoidasi.

## Opisaniya (qoralama, voqeadan boshlanadi)
Do'konga RAOS kerak, lekin qayerdan boshlashni bilmayapsizmi?
raos.uz saytida «Ariza qoldirish» tugmasini bosing, do'kon turi, nomi, ismingiz va telefoningizni yozing. Jamoamiz siz bilan bog'lanadi, do'koningizni sozlab, login va parol beradi.
Pilot davrida birinchi oy bepul, karta kerak emas. ⚠️
Kirish qanday bo'lishini oldingi videoda ko'rsatdik.
Demo uchun ariza: raos.uz

#raos #kassa #dokon #biznes #toshkent

## Muqova
- **O'lcham va sarlavha:** 1080×1920. Sarlavha markazda: «RAOS'GA QANDAY **ULANASIZ?**», bunda «ULANASIZ?» ko'k.
- **Fon:** xiralashtirilgan forma kadri.
- **Logo:** pastda kichik RAOS logosi, domen yo'q, 3:4 to'rda to'liq ko'rinadi.

## Fakt manbalari (Pos-cosmetics origin/main 65cf0b22)
- **Matnlar:** `apps/landing/src/i18n/translations.ts` (uz):
  - `nav.cta` «Ariza qoldirish»;
  - `register.*`: forma maydonlari, «Rahmat!», `successSteps`, `guarantee`;
  - `howItWorks`;
  - `features` («Pilot: birinchi oy bepul»);
  - FAQ: «Telefonda ishlaydimi?», «Yordam kerak bo'lsa?» (@raos_support).
- **Forma:** `apps/landing/src/components/sections/RegistrationForm.tsx`. Telefon `+998XXXXXXXXX`, Telegram username majburiy.
- **O'zi ro'yxatdan o'tish yo'q:** web'da sahifa yo'q. `docs/PILOT_ONBOARDING_RUNBOOK.md` bo'yicha: «landing self-serve OFF — faqat lead-forma», tenant'ni jamoa qo'lda ochadi.

## Mirzayevga savollar (tasdiqsiz joylanmaydi)
1. Ro'yxatdan o'tish faqat raos.uz'dagi ariza orqali: jamoa bog'lanadi, tenant'ni ochadi, login va parolni beradi. To'g'rimi?
2. «Pilot: birinchi oy bepul» va «karta kerak emas» hozir ham amaldami?
3. Tovarlarni kiritishga (Excel / shtrix-kod) jamoa yordam beradimi?
4. @raos_support Telegram'da ishlayaptimi? Videoda ko'rsatsak bo'ladimi?

## Narx (VoiceLab)
6 ta yangi gap, ~330 belgi × 1,5 ≈ **500 kredit**, STT tekshiruvi bilan ~560. 7-gap tayyor klip. Hozir balans 17 kredit, to'ldirish kerak. Muxlisa bilan sinov versiyasi bepul.
