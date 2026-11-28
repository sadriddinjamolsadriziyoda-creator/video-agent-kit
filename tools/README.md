# Yordamchi skriptlar

Bu skriptlar Content-agent'dan tashqarida, alohida reel va karusellar uchun yozilgan.

| Papka | Nima | Ishga tushirish |
|---|---|---|
| `stok-reel/` | 24.11 «Qaytib kelmagan mijoz» reeli. Bash + ffmpeg montaj: kadrlarni kesish, rang (sovuq/iliq), zoom, teskari o'ynatish, subtitr, SFX, end-card | `bash tools/build.sh` (`VOICE=...`, `OUT=...`), papka ichidan |
| `stok-reel/tts.py` | edge-tts ovozi | `python tts.py` |
| `stok-reel/tts_muxlisa.py` | Muxlisa ovozi. Kalit `MUXLISA_API_KEY` yoki `.muxlisa_key` faylidan olinadi | `python tts_muxlisa.py 1` |
| `karusel/make_import.py`, `make_hisobot.py` | Pillow bilan 6 slaydli karusel, 1080×1350 | `python make_import.py` → `out/` |

## ⚠️ Eskirgan CTA
`endcard.py`, `karusel/*.py` va `tts_muxlisa.py` da eski CTA turibdi: telefon raqami va «Havola va kontaktlar — post tavsifida». Bu endi ishlatilmaydi.
Qayta ishlatsang, CTA'ni almashtir: **«Demo uchun ariza qoldiring» → raos.uz**, telefon raqamisiz.

Yo'llar (`D:/RAOS_REELS/...`, `C:/Windows/Fonts/...`) shu kompyuterga bog'langan. Yangi mashinada moslang.
