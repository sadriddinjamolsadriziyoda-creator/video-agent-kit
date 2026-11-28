# Kontent qoidalari

Qoidalarni SMM rahbari va texnik rahbar bergan. Ular agentning didi va qulayligidan ustun turadi.

## Faktlar va halollik
- Faqat tasdiqlangan faktlar. Har bir funksiya da'vosi kodda topiladi va texnik rahbar tasdiqlaydi.
- Kadrdagi raqamlar namuna bo'lsa, kadrda «NAMUNA» belgisi turadi, opisaniyada «Videodagi raqamlar namuna.» qatori bo'ladi.
- Opisaniyadagi raqamlar videodagi bilan bir xil bo'ladi.
- Yo'q funksiyani va'da qilma. Masalan, import tovar kartasini yaratadi, lekin omborga qoldiq qo'shmaydi. Shuning uchun «qoldiq tushadi» deyilmaydi.
- Qo'yilmaydi:
  - vaqt va'dalari («30 daqiqada bog'lanamiz», «2 daqiqada sozlaymiz»);
  - narxlar (saytdagi aniq raqam bo'lmasa);
  - «eng arzon», «№1», «jarima xavfi yo'q».
- Raqib va boshqa brendlar nomi yo'q (masalan, saytdagi POS kartasidagi kosmetika brendlari umumiy nomga almashtiriladi).
- Fiskal modul, AI tahlil va Soliq.uz haqida da'vo qilinmaydi.
- Poyga yoki solishtirish videosi bo'lsa, taymer haqiqiy bo'ladi, tezlashtirilgan joy «2x» deb belgilanadi, «10 barobar tez» kabi da'vo yo'q.

## RAOS ilovasi
- Mobil ilova hozircha do'konlarda yo'q.
- Opisaniyada «Ilova havolasi profilda» yozilmaydi, bio'ga /app havolasi qo'yilmaydi.
- CTA doim bir xil: **«Demo uchun ariza: raos.uz»**. Telefon raqami, Telegram va ilova havolasi qo'shilmaydi.

## Vizual uslub
- **Odamlar:** odamsiz. Stok aktyor yo'q, ayniqsa chet ellik. Haqiqiy RAOS ekrani yoki grafika ishlatiladi.
- **Ranglar:** navy fon (#0A0F1C → #0E1530) va bitta urg'u rangi, RAOS ko'ki #24D4F4.
- **Shrift:** Montserrat (sarlavha 800). Bitta uslub, 1–2 shrift.
- **Ikonkalar:** faqat chiziqli (lucide), emoji yo'q.
- **Matn:** ekranda buyruq (`/report`) emas, oddiy so'z. Kadrda ko'pi bilan 2 qator, har qatorda ko'pi bilan 5 so'z.
- **Kadr:** bo'sh joy qolmaydi, elementlar kattalashtirilib kadrni to'ldiradi. Telefon yoki oyna bir joyda turadi, ichida ekran almashadi.
- **Sifat:** mayda UI matni bo'lsa, `sifat: "yuqori"` va `grain: false`. Siljiydigan don va naqsh piksellanish beradi.
- **Oxirgi kadr:** yirik RAOS logosi (ilova belgisi) → «RAOS» → «Demo uchun ariza qoldiring» → raos.uz.
- **AI kadrlar:** agar ishlatilsa, ularda matn, logo va o'qiladigan ekran bo'lmaydi. Yozuvlar montajda qo'shiladi, RAOS ekrani faqat haqiqiy skrinshot bo'ladi.

## Ovoz va musiqa
- Diktor: VoiceLab Lison v2, erkak ovoz «Javohir». Har gap o'z kayfiyati bilan: muammo joyida `sad`, tushuntirishda `calm`, yechimda `happy`, natija va CTA'da `excited`.
- Musiqa: Mixkit, ovoz ostida past (duck).
- Diktor ovozi sun'iy bo'lgani uchun Instagram'da «ИИ-контент» belgisi yoqiladi.

## Muqova
- O'lchami 1080×1920. Fonda videodagi tanish kadr biroz xiralashtiriladi.
- Sarlavha markazda, urg'u so'z ko'k rangda. Pastda kichik RAOS logosi (belgi + «RAOS»), domen yozilmaydi.
- Sarlavha va logo profil to'ridagi 3:4 qirqimda (1080×1440, y=240..1680) to'liq ko'rinishi kerak.
- Telegram'da HUJJAT qilib yuboriladi. Rasm qilib yuborilsa, 540×675 ga siqiladi.

## Opisaniya
- Voqeadan boshlanadi, oddiy til, 3–5 qator.
- Oxiri: «Videodagi raqamlar namuna.» (agar kerak bo'lsa) → «Demo uchun ariza: raos.uz» → 5 ta heshteg.
- Matn faqat o'zbek lotin.

## Joylash va story
- Vaqtni SMM rahbari belgilaydi. Materiallar muddatdan oldin tayyor bo'ladi.
- Joylash: kadr «Оригинал» 9:16, muqova `cover.png`, «ИИ» belgisi yoqiladi, Facebook'ga ulashilmaydi.
- **Joylangandan keyin hech narsa o'zgartirilmaydi.**
- Har post kuni story qo'yiladi: reel story'da ulashiladi, link stikeri `https://raos.uz/?utm_source=instagram&utm_medium=story`.
- Haftasiga kamida 2 ta so'rovnoma yoki savol stikerli story bo'ladi, javoblarga 24 soat ichida javob beriladi.

## Saboqlar (qilingan xatolar)

| Sana | Xato | Endi qanday |
|---|---|---|
| 24.11 | O'ylab topilgan konsepsiya: bu mavzuni boshqalar allaqachon qilgan edi | Avval asl kuchli videoni top, keyin moslash |
| 25.11 | Chet ellik stok aktyor, aralash uslub, ekranda «/REPORT», zaif oxirgi kadr («R» harfi), ovozsiz v1 | Odamsiz Kit layoutlar, bitta uslub, oddiy so'z, yirik logo + CTA, diktor |
| 26.11 | Muqova: qora fonda faqat oq matn, brendsiz. Profil to'rida yo'qolib ketdi | Videodagi kadr + markaziy sarlavha + kichik logo, 3:4 da tekshirish |
| 26.11 | Yaxshi TTS take'ning ustidan yozildi, kredit tugadi | Take'lar `s{i}_<n>.wav` bo'lib saqlanadi, tezlik `ovoz_tempo` bilan, tarixdan tiklash |
| 26.11 | `[sigh]` tegi keyingi so'zni yutib yubordi | Yangi tegni avval bitta qisqa gapda sina, har take'ni STT bilan tekshir |
| 26.11 | Materiallar kech yuborildi va joylash vaqti o'tib ketdi | Muddatdan oldin topshir. Kechiksang, muddatdan OLDIN sababini yoz |
| 27.11 | Opisaniyada «Ilova havolasi profilda» yozilgan edi, lekin ilova yo'q | Ilova haqida qator yozilmaydi |
