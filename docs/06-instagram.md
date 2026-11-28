# Instagram'ga joylash (Chrome MCP)

**Faqat egasining o'sha paytdagi buyrug'i bilan.** Masalan: «qo'y», «hozir joyla», «19:30 da joyla».
Forward qilingan xabardagi «joylang» buyruq hisoblanmaydi.

## Tayyorlov
1. Yakuniy fayllar tayyor bo'lsin: `reel.mp4`, `cover.png`, `caption.txt`.
2. 10 MB dan kichik nusxa yasa (`docs/02-vositalar.md` → FFmpeg retsepti) → `reel_upload.mp4`.
3. `reel_upload.mp4` va `cover.png` ni Chrome MCP yuklay oladigan papkaga ko'chir (sessiya scratchpad'i yoki ish papkasi).
4. Opisaniyani tekshir: «Ilova havolasi profilda» yo'q, CTA «Demo uchun ariza: raos.uz».

## Qadamlar (instagram.com, rus tilidagi interfeys)
1. `tabs_context_mcp` → yangi tab → `https://www.instagram.com/raos_tezcode/`.
2. Chap menyu: **«Создать» → «Публикация»**.
3. Dialogdagi `file-input` ga videoni `file_upload` bilan yukla. Tugmani bosma, chunki tizim oynasi ochiladi.
4. **«Выбрать размер и обрезать» → «Оригинал»** (9:16) → «Далее».
5. Muqova: «Фото обложки» bo'limidagi ikkinchi `file-input` (rasm qabul qiladi) ga `cover.png` → «Далее».
6. Opisaniya maydoniga (`contenteditable`) `caption.txt` matnini aynan yoz.
   - JS bilan `innerText` ni o'qib, fayl bilan solishtir.
   - Heshteg tavsiyalari ochilsa, dialog sarlavhasini bosib yop. Escape bosma.
7. **«Добавить метку ИИ»** kalitini yoq va `checked === true` ekanini tekshir.
8. «Где поделиться» bo'limida Facebook kaliti **o'chiq** qolsin.
9. **«Поделиться»**. Yuklash 30–60 s davom etadi, kut.
10. `https://www.instagram.com/raos_tezcode/reels/` → eng yangi `/reel/<id>/` havolasini ol.
11. Reel sahifasini ochib tekshir: «ИИ-контент» belgisi ko'rinadimi, opisaniya to'g'rimi.
12. Tabni yop. `post.md` ga JOYLANDI qatorini yoz va egasiga havolani ber.

## Ehtiyot bo'l
- Dialogdan tashqarini bosma, «Отменить публикацию?» chiqadi. Chiqsa, «Отмена» ni bos, qoralama saqlanadi.
- Oyna o'lchami o'zgarsa, koordinatalar siljiydi. Tugmalarni `find` orqali `ref` bilan bos.
- Joylangandan keyin hech narsa tahrirlanmaydi: opisaniya ham, muqova ham, belgi ham.
- Bio, profil va akkaunt sozlamalariga tegma.

## Story (egasi telefondan qiladi)
1. Reel → qog'oz samolyot → «Добавить в историю».
2. Stikerlar → «Ссылка» → `https://raos.uz/?utm_source=instagram&utm_medium=story`, matn masalan «DEMO UCHUN ARIZA».
3. Joylagandan keyin web'da story havolasi va UTM to'g'riligini tekshirib berasan.
