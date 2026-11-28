# Video Agent Kit — RAOS / Tezcode reellari

Bu repo AI agentga (Claude Code, Codex, Cursor) Instagram reel yasash ishini topshirish uchun. Ichida ish tartibi, vositalar, skillar, MCP, saytlar, promptlar, qoidalar va joylangan reellarning namunalari bor.

**Kod bu yerda emas.** Render va yig'ish kodi kompaniya reposida turadi: `Tezcode-marketing-department/Content-agent`.
- Remotion loyihasi: `promo-reels/`.
- Python quvuri: `hermes/v3/` (ssenariy → yig'ish → QC).

Agentga shu repoga ham kirish berilishi kerak.

> ⚠️ **Content-agent'da hali commit qilinmagan fayllar bor.** Ular faqat Jamoliddinning kompyuterida turibdi:
> - `promo-reels/src/lib/raosKit.tsx` — RAOS Kit layoutlari;
> - `promo-reels/src/raos/bonus/` — qo'llanma film;
> - `promo-reels/tools/tts_voicelab.py`, `tts_muxlisa.py` — ovoz skriptlari;
> - `hermes/v3/yig.py`, `ssenariy.py`, `LAYOUTS.md` va boshqa fayllardagi o'zgarishlar.
>
> Agent boshqa kompyuterda ishlashi uchun avval ularni Content-agent'ga PR qilib qo'shish kerak.

## Agentga qanday beriladi

1. Agent ikkala repoga kirishi kerak: shu repo va `Content-agent`.
2. Kalitlarni o'zing faylga yozasan (pastdagi jadval). Agentga chatda kalit berma.
3. Agentga birinchi xabar:
   > `AGENTS.md` ni o'qi va unga amal qil. Vazifa: <mavzu>, joylash sanasi <sana>. Avval reja va faktlar ro'yxatini ko'rsat, men tasdiqlagach qur.

Claude Code `CLAUDE.md` ni o'zi o'qiydi, u esa `AGENTS.md` ni ulaydi. Qo'shimcha skill: `skills/reel-maker/`.

## Xarita

| Fayl | Nima bor |
|---|---|
| [AGENTS.md](AGENTS.md) | Agent uchun asosiy yo'riqnoma: rol, ruxsatlar, ish tartibi, nima topshiriladi |
| [docs/01-jarayon.md](docs/01-jarayon.md) | 12 qadam: brief → referens → fakt → ssenariy → spec → ovoz → render → muqova → QC → topshirish → joylash → hisobot |
| [docs/02-vositalar.md](docs/02-vositalar.md) | Dasturlar, skriptlar, buyruqlar, ffmpeg retseptlari |
| [docs/03-skillar-va-mcp.md](docs/03-skillar-va-mcp.md) | Qaysi skill va MCP kerak, qanday o'rnatiladi |
| [docs/04-saytlar.md](docs/04-saytlar.md) | TTS, musiqa, stok, rasm, hujjat saytlari |
| [docs/05-qoidalar.md](docs/05-qoidalar.md) | Kontent qoidalari va qilingan xatolardan saboqlar |
| [docs/06-instagram.md](docs/06-instagram.md) | Chrome MCP orqali joylash qadamlari va story |
| [prompts/](prompts/) | Ssenariy, ovoz, muqova, opisaniya, AI-video, tasdiq xabari va post.md shablonlari |
| [examples/](examples/) | Joylangan reellarning spec.json, opisaniya va post.md fayllari |
| [skills/reel-maker/SKILL.md](skills/reel-maker/SKILL.md) | Claude Code skilli: reel yasash tartibi |
| [mcp/mcp.example.json](mcp/mcp.example.json) | MCP sozlamasi namunasi (kalitsiz) |

## Kalitlar (repoga HECH QACHON kirmaydi)

| Nima | Qayerda turadi | Kim ishlatadi |
|---|---|---|
| VoiceLab API kaliti (`vlk_...`) | bitta qatorli fayl, yo'li `VOICELAB_KEY_FILE` muhit o'zgaruvchisida | `tts_voicelab.py` |
| Muxlisa API kaliti | bitta qatorli fayl, yo'li `MUXLISA_KEY_FILE` da | `tts_muxlisa.py` |
| Gemini API kaliti | `~/.hermes/.env` → `GEMINI_API_KEY` | `qc.py` (kadr tekshiruvi) |
| Telegram bot (ixtiyoriy) | `~/content-bot/.env` → `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | `tg_yubor.py` |
| WorkControl tokeni (ixtiyoriy) | `~/.workcontrol/token` | workcontrol MCP |

Kalitni chatga, logga, commit'ga chiqarma. Kalit fayllari `.gitignore` da.

## Natija qayerga tushadi

Har reel uchun papka: `D:/RAOS_REELS/<nom>-v<n>/`

| Fayl | Nima |
|---|---|
| `reel.mp4` | Yakuniy video |
| `reel_upload.mp4` | Chrome orqali yuklash uchun 10 MB dan kichik nusxa |
| `cover.png` | Muqova 1080×1920 |
| `cover_grid.jpg` | Profil to'ridagi 3:4 ko'rinish |
| `caption.txt` | Opisaniya |
| `post.md` | Hamma ma'lumot: vaqt, faktlar manbasi, tasdiq, joylash holati |
