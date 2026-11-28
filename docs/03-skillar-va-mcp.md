# Skillar va MCP

## Skillar (Claude Code)

| Skill | Nima uchun | O'rnatish |
|---|---|---|
| `remotion-best-practices` va `remotion-*` (create, render, studio, markup, captions, multimedia, docs, upgrade…) | Remotion kompozitsiya yozish, render, subtitr, audio. Rasmiy skillar, versiya 4.0.x | `npx skills add remotion-dev/skills` (yoki remotion.dev/docs/ai sahifasidagi buyruq) |
| `reel-maker` (shu repoda) | Bizning ish tartibimiz: fakt → spec → ovoz → render → QC → topshirish | `skills/reel-maker` papkasini `~/.claude/skills/` ga ko'chir |
| `humanizer` (ixtiyoriy) | Opisaniya matnidan «AI ohangini» olib tashlash | `github:blader/humanizer` |
| `html-demo` (ixtiyoriy) | Ilova ekranini HTML'da jonli chizish (demo oyna) | Claude Code skillari ro'yxatidan |
| `workcontrol` (ixtiyoriy) | WorkControl tasklari bilan ishlash qoidalari | Kompaniya beradigan prompt bo'yicha |

Remotion haqida savol tug'ilsa, avval `remotion-docs` skilli yoki Context7 MCP'dan o'qi. Xotiradan javob berma.

## MCP serverlar

| MCP | Nima uchun | Ulash |
|---|---|---|
| **Claude in Chrome** | Instagram'ga joylash va tekshirish, Insights, Gemini web, sayt skrinshotlari | Chrome'ga «Claude in Chrome» kengaytmasini o'rnat, Claude Code'da `/chrome` |
| **Context7** | Remotion, FFmpeg va boshqa kutubxonalarning yangi hujjatlari | `claude mcp add --transport http context7 https://mcp.context7.com/mcp` |
| **workcontrol** (ixtiyoriy) | Task holati, izoh, REVIEW (yozish faqat egasi buyrug'i bilan) | Lokal `node ~/.workcontrol/mcp/server.mjs`, token `~/.workcontrol/token` da |
| **telegram** (ixtiyoriy, lokal) | Telegram xabarlarini o'qish | Egasining lokal serveri. Yuborish faqat buyruq bilan |

Namuna konfiguratsiya: [mcp/mcp.example.json](../mcp/mcp.example.json). Unda kalit yo'q. Tokenlar faylda turadi, konfiguratsiyaga yozilmaydi.

## Chrome MCP bilan ishlash bo'yicha eslatmalar
- **Fayl yuklash:** `file_upload` faqat sessiyaga ruxsat berilgan papkadagi faylni oladi va 10 MB dan oshmasligi kerak. Videoni avval scratchpad yoki ish papkasiga ko'chir va siqib ol.
- **Tablar:** sessiya boshida `tabs_context_mcp` chaqir. Eski tab ID'larini ishlatma.
- **JavaScript natijasi:** URL'da query bo'lsa, kengaytma natijani bloklaydi. To'liq URL o'rniga kerakli qismlarini qaytar.
- **Instagram web cheklovlari:** story va link stikeri qo'yib bo'lmaydi, buni telefon qiladi.
- **Dialoglar:** alert/confirm chiqaradigan tugmalarni bosma.
