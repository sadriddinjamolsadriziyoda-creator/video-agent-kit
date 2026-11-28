---
name: reel-maker
description: Make an Instagram reel for @raos_tezcode (RAOS POS) end to end — facts from code, beat-map script, spec.json for the Content-agent pipeline (Remotion V3Reel + RAOS Kit layouts), VoiceLab voice with moods, cover, caption, QC, upload copy under 10 MB, and posting via Claude in Chrome only on the owner's command. Use when asked to make, fix, or post a RAOS/Tezcode reel, cover, or caption.
---

# Reel maker (RAOS)

Read these before starting, in this order:
1. `AGENTS.md` — permissions and the short flow.
2. `docs/05-qoidalar.md` — content rules (they override taste).
3. `docs/01-jarayon.md` — the 12 steps with commands.

## Flow
1. **Brief:** topic, posting date and time, deadline. Ask when unclear.
2. **Reference:** find the proven original video on the topic first.
3. **Facts:** each claim → `Pos-cosmetics` code `file:line`, plus a confirmation question for the tech lead (`prompts/05-tasdiq-xabari.md`). Nothing unconfirmed goes on screen or into the caption.
4. **Script:** 6-scene beat map (`prompts/01-ssenariy.md`), Kit layouts.
5. **spec.json:** copy the closest `examples/*/spec.json` and edit. Put it in `~/hermes/work/<date>/<project>/`.
6. **Voice:** VoiceLab lison-v2, Javohir, mood per scene (`prompts/02-ovoz.md`).
   - Count credits first; top-ups are the owner's call.
   - Never overwrite takes. STT-check each one.
7. **Build:** `python ~/hermes/v3/yig.py <spec.json> --no-send`.
8. **QC:**
   - look at 8 frames yourself;
   - run `qc.py` and `reel_check.py`;
   - make sure the numbers match the caption.
9. **Deliver** to `D:/RAOS_REELS/<name>-v<n>/`: reel.mp4, cover.png, cover_grid.jpg, caption.txt, post.md (`prompts/06-post-shablon.md`).
10. **Post** only when the owner says so, following `docs/06-instagram.md`:
    - AI label on, Facebook off;
    - verify the link;
    - change nothing after posting.
11. **Story:** the owner adds it from the phone, with the link sticker to `https://raos.uz/?utm_source=instagram&utm_medium=story`.

## Never
- Print or commit API keys or tokens.
- Send Telegram messages or DMs, or write WorkControl comments, without the owner's command.
- Write "Ilova havolasi profilda", competitor names, price or time promises.
- Use stock people for RAOS.
