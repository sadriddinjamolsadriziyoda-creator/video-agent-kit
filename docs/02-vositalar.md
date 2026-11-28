# Vositalar

## Dasturlar

| Dastur | Versiya / izoh | Nima uchun |
|---|---|---|
| Node.js | 20+ | Remotion |
| Remotion | `remotion` va `@remotion/cli` 4.0.484, React 18.3.1 (`promo-reels/package.json`) | Videoni React komponentlaridan render qilish |
| Python | 3.11+ | `hermes/v3` quvuri, TTS, muqova, mux |
| Python venv `browser` | `playwright` (`hermes/requirements-browser.txt`) | Gemini web rasm, `cover.py` |
| Python venv `stt` | `numpy`, `librosa` (`hermes/requirements-media.txt`) | Musiqa tahlili, SFX, reel_check |
| Pillow | `pip install pillow` | Muqova va karusel slaydlari |
| FFmpeg + ffprobe | PATH'da bo'lishi kerak | Mux, siqish, kadr olish, loudness |
| Google Chrome + «Claude in Chrome» kengaytmasi | — | Instagram'ga joylash, tekshirish, Gemini web |
| Claude Code CLI | `claude -p` | `ssenariy.py` spec yozadi |
| Git | — | Content-agent va Pos-cosmetics repolari |

## Content-agent skriptlari

Repo: `Tezcode-marketing-department/Content-agent`.

### `hermes/v3/` — asosiy quvur

| Skript | Ishi | Buyruq |
|---|---|---|
| `ssenariy.py` | Claude'ga bitta so'rov beradi va `spec.json` oladi | `python ssenariy.py raos --out spec.json [--model opus] [--dry]` |
| `yig.py` | spec → rasm → render → musiqa → mux → muqova → opisaniya → jurnal | `python yig.py spec.json --no-send [--sinov] [--skip-images] [--fix qc.json]` |
| `qc.py` | Tayyor reel kadrlarini Gemini vision bilan tekshiradi | `python qc.py reel.mp4 [--frames 8]` |
| `SPEC.md` | `spec.json` formati | — |
| `LAYOUTS.md` | Har bir layoutning props jadvali | — |

### `hermes/` — yordamchilar

| Skript | Ishi |
|---|---|
| `musiqa_top.py` | Mixkit'dan musiqa qidiradi, BPM va energiyani hisoblaydi: `python musiqa_top.py raos "corporate,upbeat" --n 3` |
| `gem2.py` | Gemini web orqali rasm yaratadi (Chrome profili kerak). RAOS'da odam rasmi ishlatilmaydi |
| `tg_yubor.py`, `tg_album.py` | Telegram bot orqali video va muqova yuboradi. Faqat egasi buyrug'i bilan |

### `promo-reels/tools/` — media vositalari

| Skript | Ishi |
|---|---|
| `tts_voicelab.py` | VoiceLab Lison v2: matn va kayfiyat → 48 kHz WAV. Kalit `VOICELAB_KEY_FILE` dan olinadi |
| `tts_muxlisa.py` | Muxlisa: matn → WAV. Speaker 1 erkak, 0 ayol. Kalit `MUXLISA_KEY_FILE` dan |
| `cover.py` | Muqova 1080×1920 va `_grid.jpg` yasaydi. `--center --wordmark RAOS` — RAOS uslubi |
| `mux_reel.py`, `mux_cues.py`, `mux_voice.py` | Musiqa, SFX va ovozni videoga qo'shadi |
| `reel_check.py` | Kadr takrori, sahna uzunligi, audio darajasini tekshiradi |
| `sfx_gen.py`, `sfx_gen2.py` | UI tovushlarini (whoosh, tick, pop, nota) numpy bilan sintez qiladi |
| `word_timings.py` | Jumla taymingidan so'z taymingini chiqaradi (subtitr uchun) |
| `jurnal_add.py` | Kontent jurnaliga qator qo'shadi (takrorlanmaslik uchun) |

### `promo-reels/src/` — Remotion

| Fayl | Nima |
|---|---|
| `v3/V3Reel.tsx`, `v3/registry.ts` | spec'dan video yig'adigan kompozitsiya (`V3Reel`) |
| `lib/raosKit.tsx` | RAOS Kit layoutlari: KitText, KitTgLock, KitTgReport, KitExcel, KitWebUpload, KitEnd va boshqalar |
| `raos/bonus/` | `KitFilm`: uzluksiz qo'llanma film (brauzer 3D rakursda, kamera kursor ortidan) |
| `lib/layouts.tsx` | Umumiy layoutlar (PhotoCenter, TypoSlide, BrandCard…) |

## Shu repodagi skriptlar (`tools/`)

| Papka | Nima |
|---|---|
| `tools/stok-reel/` | 24.11 «Qaytib kelmagan mijoz» reeli: Pexels stok, edge-tts/Muxlisa, SFX va end-card bash+ffmpeg bilan. Buyruq: `bash tools/build.sh` (`VOICE=...`, `OUT=...`). Eslatma: RAOS'da endi odamli stok ishlatilmaydi, bu faqat montaj texnikasi uchun namuna |
| `tools/karusel/` | Pillow bilan 1080×1350 karusel slaydlari (import va hisobot mavzulari) |

## FFmpeg retseptlari

**Chrome orqali yuklash uchun 10 MB dan kichik fayl** (25 s → ~9,3 MB):
```bash
ffmpeg -y -i reel.mp4 -c:v libx264 -preset slow -b:v 2850k -pass 1 -an -f null NUL
ffmpeg -y -i reel.mp4 -c:v libx264 -preset slow -b:v 2850k -pass 2 -c:a aac -b:a 128k -movflags +faststart reel_upload.mp4
```
Linux yoki macOS'da `NUL` o'rniga `/dev/null`. Bitrate = (9,3 MB × 8) / uzunlik (s) − 128k.

**Tekshirish uchun har 3 soniyada bitta kadr:**
```bash
ffmpeg -i reel.mp4 -vf fps=1/3,scale=540:-1 kadr_%02d.jpg
```

**Loudness (maqsad ~ −14 LUFS, cho'qqi −1 dB dan past):**
```bash
ffmpeg -i reel.mp4 -af loudnorm=print_format=summary -f null NUL
```

**Video ma'lumoti:**
```bash
ffprobe -v error -show_entries format=duration,bit_rate:stream=codec_name,width,height,r_frame_rate -of compact reel.mp4
```
