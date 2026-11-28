# Ish tartibi: briefdan joylashgacha

Yo'llar Windows mashinasidagi holatda berilgan:
- `~/hermes` → `Content-agent/hermes`;
- `~/Desktop/promo-reels` → `Content-agent/promo-reels`.

Bu ikkalasi symlink. Yangi mashinada ularni `Content-agent/docs/HANDOFF.md` dagidek yarating.

---

## 0. Brief
Egasidan yoki WorkControl taskidan quyidagilarni ol:
- **mavzu:** bitta jumla;
- **format:** reel, odatda 20–25 s; qo'llanma film 40–50 s;
- **joylash sanasi va soati:** SMM rahbari belgilaydi;
- **muddat:** materiallar qachongacha tayyor bo'lishi kerak.

Tushunmagan joyni so'ra, taxmin qilma.

## 1. Referens
- Avval shu mavzuda allaqachon kuchli bo'lgan asl videoni top. Undan hook, tuzilma va ritmni olasan, RAOS faktlari bilan moslaysan.
- Web qidiruv Instagram reellarini topmaydi. Egasidan havola so'ra yoki Chrome MCP bilan Instagram'da ko'r.
- Uslub uchun oldingi reellarimiz: `examples/hisobot-v4` (haqiqiy Telegram ekrani) va `examples/import-v1` (haqiqiy web panel). Ikkalasi navy + cyan, odamsiz.

## 2. Faktlar
- Har bir funksiya da'vosini RAOS kodida top: `AI-automatization/Pos-cosmetics`, `origin/main`. Commit hash va `fayl:qator` ni yoz.
  - Masalan, 20:00 hisobot: `apps/bot/src/cron/alerts.cron.ts`.
  - Import: `apps/web/src/app/(admin)/catalog/import/page.tsx` va `apps/web/src/i18n/locales/uz.json`.
- Ekrandagi matnlar (tugma nomlari, sarlavhalar) aynan `uz.json` va komponentlardan olinadi.
- Tasdiq uchun texnik rahbarga savol tayyorla: [prompts/05-tasdiq-xabari.md](../prompts/05-tasdiq-xabari.md). Javob «ha» yoki «yo'q, …» bo'lsa yetarli.
- Tasdiqlanmagan da'vo kadrga ham, opisaniyaga ham kirmaydi.

## 3. Ssenariy (beat map)
Shablon: [prompts/01-ssenariy.md](../prompts/01-ssenariy.md). 25 soniyalik reel uchun 6 ta sahna:

| # | Vaqt | Vazifa |
|---|---|---|
| 1 | 0–4.5 s | Hook: savol yoki vaziyat, og'riq |
| 2–5 | 4.5–20.5 s | Yechim: haqiqiy ekran, bitta g'oya har sahnada |
| 6 | 20.5–25 s | Yirik RAOS logosi → «Demo uchun ariza qoldiring» → raos.uz |

- Kadrda 2 qatordan ko'p bo'lmaydi, har qatorda ko'pi bilan 5 so'z.
- Bo'sh kadr bo'lmaydi: elementlar kattalashtirilib kadrni to'ldiradi.

## 4. spec.json
- Format: `~/hermes/v3/SPEC.md`, layoutlar: `~/hermes/v3/LAYOUTS.md`.
- RAOS uchun Kit layoutlar: `promo-reels/src/lib/raosKit.tsx`. Ro'yxati [prompts/01-ssenariy.md](../prompts/01-ssenariy.md) da.
- Namunalar: `examples/*/spec.json`. Yangisini eng yaqin namunadan ko'chirib boshla.
- Ish papkasi: `~/hermes/work/<YYYY-MM-DD>/<loyiha-nom>/spec.json`.

Muhim maydonlar:

| Maydon | Qiymat |
|---|---|
| `ovoz_engine` | `"voicelab"` (yakuniy) yoki `"muxlisa"` (bepul sinov) |
| `ovoz_voice` / `ovoz_model` | `voice_fa56cecf-9b0b-45ba-9ec3-494efb5b301f` (Javohir) / `lison-v2` |
| sahna `ovoz` | diktor gapi |
| sahna `kayfiyat` | `sad`, `calm`, `happy`, `excited` |
| sahna `ovoz_tempo` | tayyor klipni tezlatish yoki sekinlatish (ffmpeg atempo). TTS qayta chaqirilmaydi |
| `musiqa_id` / `musiqa_start` | Mixkit trek id va boshlanish soniyasi |
| `muqova` | `{"bg", "title", "center": true, "logo": "raos-mark.png", "wordmark": "RAOS"}`. Sarlavhada `<br>` qator, `*so'z*` urg'u |
| `sifat` / `grain` | mayda UI matni bo'lsa `"yuqori"` / `false` |
| `opisaniya` | tayyor opisaniya matni |

## 5. Ovoz (TTS)
Qoidalar: [prompts/02-ovoz.md](../prompts/02-ovoz.md).
- **Kredit:** VoiceLab pullik, Lison v2 bir belgiga 1,5 kredit. Avval hisobla va egasiga ayt. Kredit to'ldirishni faqat egasi qiladi.
- **Take'lar:** ustidan yozma, `s{i}_<n>.wav` qilib saqla. Har take'ni STT bilan tekshir: so'z tushib qolmaganmi.
- **Vaqt:** sahnaga sig'masa `ovoz_tempo` bilan moslanadi, TTS qayta chaqirilmaydi.
- **Tiklash:** yo'qolgan take VoiceLab tarixidan (`GET /v1/tts/generations`) bepul qayta yuklanadi.

## 6. Render va yig'ish
```bash
python ~/hermes/v3/yig.py ~/hermes/work/<sana>/<loyiha>/spec.json --no-send
```
`yig.py` bosqichlari:
1. spec o'qish;
2. rasmlar;
3. Remotion render (`V3Reel`);
4. musiqa;
5. mux (ovoz + musiqa + SFX);
6. muqova;
7. opisaniya;
8. siqish;
9. jurnal va `reel_check`;
10. Telegram (`--no-send` bilan o'tkazib yuboriladi).

Kalitlar:
- `--sinov` — jurnallarni «SINOV» deb belgilaydi;
- `--skip-images` — Gemini rasm yaratmaydi;
- `--fix qc.json` — QC xatosidan keyin bitta avtomatik tuzatish.

Natija ish papkasida: `render.mp4`, `reel.mp4`, `cover.png`, `caption.txt`, `holat.json`.

Faqat Remotion render (tekshirish uchun):
```bash
cd ~/Desktop/promo-reels
npx remotion render V3Reel out/<Loyiha>_<NOM>_render.mp4 --props=<props.json> --muted
npx remotion studio   # brauzerda ko'rish
```

## 7. Muqova
Qoidalar: [prompts/03-muqova-va-opisaniya.md](../prompts/03-muqova-va-opisaniya.md). `yig.py` uni `cover.py --center` bilan yasaydi. Profil to'rida qanday ko'rinishini `cover_grid.jpg` (3:4 qirqim) da tekshir.

## 8. QC (sifat tekshiruvi)
- 8 ta kadrni o'zing ko'r: `ffmpeg -i reel.mp4 -vf fps=1/3,scale=540:-1 kadr_%02d.jpg`.
- `python ~/hermes/v3/qc.py reel.mp4` — Gemini vision kadrlarni tekshiradi va `qc.json` yozadi.
- `python ~/Desktop/promo-reels/tools/reel_check.py reel.mp4 --project raos` tekshiradi:
  - oldingi videolar bilan kadr takrori;
  - 2,5 s dan qisqa sahnalar;
  - audio max −1 dB dan oshmasligi.
- Ovoz: har gap eshitiladi, kayfiyat to'g'ri, so'z yutilmagan.
- Raqamlar kadrda va opisaniyada bir xil. Namuna bo'lsa, «NAMUNA» belgisi bor.

## 9. Topshirish
- Papka: `D:/RAOS_REELS/<nom>-v<n>/` → `reel.mp4`, `cover.png`, `cover_grid.jpg`, `caption.txt`, `post.md`.
- `post.md` shabloni: [prompts/06-post-shablon.md](../prompts/06-post-shablon.md).
- SMM rahbariga xabar matnini tayyorla. Uni egasi o'zi yuboradi. Muqovani Telegram'da HUJJAT qilib yuborish kerak, aks holda siqiladi.

## 10. Joylash (faqat egasining buyrug'i bilan)
Qadamlar: [docs/06-instagram.md](06-instagram.md).
1. 10 MB dan kichik `reel_upload.mp4` yasaladi.
2. Chrome MCP orqali joylanadi: kadr «Оригинал», muqova, opisaniya aynan `caption.txt`, «ИИ» belgisi yoqiladi, Facebook o'chiq qoladi.
3. Havola tekshiriladi.

## 11. Story
Instagram web story qo'ya olmaydi, shuning uchun story'ni egasi telefondan qo'yadi:
1. reel → «Добавить в историю»;
2. link stikeri `https://raos.uz/?utm_source=instagram&utm_medium=story`.

## 12. Hisobot
- `post.md` ga: `JOYLANDI: <sana soat>, <havola>, sozlamalar`.
- WorkControl taskiga izoh va REVIEW'ga topshirish faqat egasi «yoz» yoki «topshir» desa. Dalil: reel havolasi, muqova va opisaniya, fakt tasdig'i.
