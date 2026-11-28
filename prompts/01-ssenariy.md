# Ssenariy prompti (beat map)

Bu shablonni agentga yoki o'zingga topshiriq qilib ber. `<...>` joylarini to'ldir.

---

```
9:16, 1080×1920, 30 fps, ~25 s Instagram reel. Akkaunt: @raos_tezcode.
Mavzu: <bitta jumla>.
Auditoriya: O'zbekistondagi 1–3 filialli do'kon egasi.
Og'riq: <egasi nimadan qiynaladi>.
Insight: <nega bu yechim unga kerak>.
Faktlar (kod manbasi bilan): <fayl:qator — da'vo>, ... (faqat tasdiqlanganlar)

Uslub:
- odamsiz, bitta uslub: navy fon #0A0F1C → #0E1530, bitta urg'u RAOS ko'ki #24D4F4, Montserrat 800;
- telefon yoki brauzer oynasi bir joyda turadi, ichida HAQIQIY RAOS ekrani almashadi (matnlar uz.json'dan aynan);
- namuna raqamlar kadrda «NAMUNA» belgisi bilan;
- kadrda ≤ 2 qator, qatorda ≤ 5 so'z, bo'sh joy qolmaydi;
- oxirgi kadr: yirik RAOS logosi → «RAOS» → «Demo uchun ariza qoldiring» → raos.uz.

Diktor: o'zbekcha, erkak ovoz, har gapga kayfiyat (sad | calm | happy | excited).

Chiqish: beat map jadvali
| # | Vaqt | Kadr (layout) | Yuqori sarlavha | Diktor (kayfiyat) |
+ opisaniya qoralamasi + muqova sarlavhasi + texnik rahbarga savollar ro'yxati.
```

---

## 25 soniyalik reel tuzilmasi

| # | Vaqt | Nima |
|---|---|---|
| 1 | 0–4.5 s | Hook: savol yoki vaziyat («Yangi tovar keldi. Hammasini qo'lda yozasizmi?») |
| 2 | 4.5–9 s | 1-qadam yoki muammo sahnasi |
| 3 | 9–14 s | Yechim: asosiy ekran |
| 4 | 14–17.5 s | Natija |
| 5 | 17.5–20.5 s | Qo'shimcha foyda yoki yordam |
| 6 | 20.5–25 s | Logo + CTA |

Qo'llanma film (40–50 s) ham shu tuzilmada, faqat ko'proq qadam bilan. Qarang: `examples/bonus-v1/post.md`.

## RAOS Kit layoutlari (`promo-reels/src/lib/raosKit.tsx`)

Props'larni tipdan o'qi. Eng yaxshi namuna — `examples/*/spec.json`.

| Layout | Qayerda ishlatilgan | Nima ko'rsatadi |
|---|---|---|
| `KitText` | import 1 va 5-sahna, hisobot 1-sahna | Katta matn qatorlari, `*so'z*` ko'k urg'u, `linesAt` — qator chiqish vaqti |
| `KitTgLock` | hisobot 2 | Telefon qulf ekrani, 19:59 → 20:00, Telegram bildirishnomasi |
| `KitTgReport` | hisobot 3 | Telegram chatdagi kunlik hisobot, bo'limlar diktor bilan yonadi |
| `KitTgMenu` | hisobot 4 | Bot «Menyu» tugmasi va buyruqlar ro'yxati |
| `KitTgAlert` | hisobot 5 | Kam qoldiq ogohlantirishi |
| `KitExcel` | import 2 | Excel oynasi, «Import shablon» varag'i qatorma-qator to'ladi |
| `KitWebUpload` | import 3 | app.raos.uz «Mahsulot import»: fayl sudraladi, «Import qilish» bosiladi |
| `KitWebResult` | import 4 | «Import natijalari»: yaratildi va yangilandi, toast |
| `KitEnd` | hamma reellarning oxiri | Yirik logo + CTA |
| `KitFilm` | bonus film | Uzluksiz film: brauzer 3D rakursda, kamera kursor ortidan yuradi |
| `KitList`, `KitClock`, `KitPhoneReport`, `KitMenu`, `KitAlert`, `KitSheet`, `KitImport` | hisobot v3 va import qoralamalari | Oldingi versiyalar, yangi reelda avval `KitTg*` va `KitWeb*` ni tanla |

## Ssenariy yozishda tekshir
- [ ] Hook birinchi 1–2 soniyada og'riqni aytadi.
- [ ] Har sahnada bitta g'oya.
- [ ] Har bir da'voning kod manbasi bor.
- [ ] Ekrandagi so'zlar RAOS interfeysidagi bilan bir xil.
- [ ] Raqib nomi, narx va vaqt va'dasi yo'q.
- [ ] Oxirida bitta CTA.
