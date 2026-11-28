# Diktor matni va TTS

## Matn yozish qoidalari
- Har sahnaga bitta qisqa gap, 6–10 so'z. Diktor sahnadan uzun bo'lmasin.
- Qisqartma va belgilarni so'z bilan yoz:
  - «raos.uz» → «raos nuqta uz»;
  - «RAOS» → «Raos»;
  - «email» → «imeyl».
- Raqamni so'z bilan yoz, agar TTS noto'g'ri o'qisa.
- Kayfiyat sahnaning ma'nosiga mos bo'lsin:

| Sahna | Kayfiyat |
|---|---|
| Muammo, hook savoli | `sad` |
| Tushuntirish, qadam | `calm` |
| Yechim, qulaylik | `happy` |
| Natija, CTA | `excited` |

## VoiceLab (yakuniy ovoz)
- Model `lison-v2`, ovoz Javohir (`voice_fa56cecf-9b0b-45ba-9ec3-494efb5b301f`), `speed` 1.0.
- Kayfiyat matn boshiga teg qilib qo'yiladi: `[sad] Hammasini qo'lda yozasizmi?`. `tts_voicelab.py --mood sad` buni o'zi qiladi.
- Teglar o'qilmaydi, STT bilan tekshirilgan.
- `[sigh]` gap o'rtasida keyingi so'zni yutadi. Ishlatma yoki avval sina.
- Narx: 1,5 kredit/belgi, teglar ham hisoblanadi. 6 gap × ~55 belgi ≈ 500 kredit, STT tekshiruvi bilan ~560.

Agentga buyruq:
```
Har sahna uchun diktor gapini va kayfiyatini yoz. Belgilar sonini va VoiceLab kreditini hisobla (1,5 × belgi).
Kredit yetmasa, to'xta va egasiga ayt. Har take'ni s{i}_<n>.wav qilib saqla, eskisini o'chirma.
Har take'ni STT bilan tekshir: matn to'liq o'qilganmi. Eng yaxshisini tanla.
Vaqt sig'masa, sahnaga ovoz_tempo qo'y (0.9–1.1), TTS'ni qayta chaqirma.
```

## Muxlisa (bepul sinov)
- Kayfiyat yo'q. Ritm va vaqtni tekshirish uchun ishlatiladi.
- `tts_muxlisa.py --speaker 1` (Asomiddin, erkak). Yakuniy ovoz VoiceLab'da yoziladi.
