# Saytlar va servislar

## Ovoz (TTS)

| Servis | Manzil | Izoh |
|---|---|---|
| **VoiceLab** (asosiy) | API `https://api.voicelab.uz/v1`, hujjat `https://docs.voicelab.uz/api/tts` | Lison v2: kayfiyat teglari, ovoz «Javohir». 1,5 kredit/belgi, pullik |
| **Muxlisa AI** (sinov) | API `https://service.muxlisa.uz/api/v2/tts`, hujjat `https://muxlisa.uz/uz/docs/v2` | Kayfiyatsiz. Speaker 1 Asomiddin (erkak), 0 Maftuna (ayol). Ritm va vaqtni sinash uchun |
| Microsoft Edge TTS | `edge-tts` (pip) | Eng birinchi reelda ishlatilgan (uz-UZ-SardorNeural/MadinaNeural). Sifati past, endi ishlatilmaydi |

### VoiceLab API tafsilotlari
- **Sintez:** `POST /v1/tts`, sarlavha `Authorization: Bearer <vlk_...>`. Body: `{"text", "language": "uz", "voice_id", "model_id": "lison-v2", "speed"}`.
- **Javob:** 200 bo'lsa darhol WAV (24 kHz). 202 bo'lsa `/v1/tts/generations/{id}` ni so'rab tur.
- **audio_url:** imzolangan havola Python-urllib User-Agent'iga 403 beradi, o'z UA'ingni yubor.
- **Ovozlar ro'yxati:** `GET /v1/voices?language=uz`. Javohir = `voice_fa56cecf-9b0b-45ba-9ec3-494efb5b301f`.
- **Tarix:** `GET /v1/tts/generations?limit=…`. Eski take'lar bepul qayta yuklanadi.
- **STT:** `POST /v1/stt` (multipart audio, `language=uz`, `Idempotency-Key` UUID). Take'ni tekshirish uchun, bu ham kredit oladi.
- **Adashtirmaslik:** `back.aisha.group` va `X-Api-Key` sarlavhasi bu kalit bilan ishlamaydi.

## Musiqa va stok

| Sayt | Manzil | Izoh |
|---|---|---|
| **Mixkit** | `https://mixkit.co/free-stock-music/` | Bepul litsenziya. `musiqa_top.py` shu yerdan oladi. Ishlatilgan treklar: «It's Love» (834), «PlaceIt World 01» (724), «House 02» (744) |
| Pexels | `https://www.pexels.com/videos/` | Bepul stok video. RAOS'da odamli stok endi ishlatilmaydi |

## Rasm va video generatsiya

| Servis | Manzil | Izoh |
|---|---|---|
| Gemini (web) | `https://gemini.google.com/app` | `gem2.py` orqali fon rasmlari. Matn, logo va o'qiladigan ekran generatsiya qilinmaydi |
| Gemini API | `https://aistudio.google.com/` | `qc.py` uchun kalit (vision tekshiruv) |
| Veo / Kling / Seedance | — | AI-video promptlari tayyorlangan (`prompts/04-ai-video.md`), hali ishlab chiqarishda ishlatilmagan |

## Hujjatlar va uslub

| Sayt | Manzil |
|---|---|
| Remotion hujjatlari | `https://www.remotion.dev/docs` |
| Uslub referensi (uzluksiz kadr, beat map) | `https://prompt-motion.com`, faqat uslub uchun |

## RAOS manbalari

| Nima | Manzil |
|---|---|
| Instagram akkaunt | `https://www.instagram.com/raos_tezcode/` |
| Sayt (CTA) | `https://raos.uz` |
| Story link stikeri | `https://raos.uz/?utm_source=instagram&utm_medium=story` |
| Web panel (ekranlar uchun) | `https://app.raos.uz` |
| Kod (faktlar) | GitHub `AI-automatization/Pos-cosmetics` |
| Video kodi | GitHub `Tezcode-marketing-department/Content-agent` |
