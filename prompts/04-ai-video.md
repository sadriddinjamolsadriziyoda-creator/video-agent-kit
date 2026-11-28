# AI-video promptlari (image-to-video)

Holat: reja. Veo, Kling yoki Seedance uchun tayyorlangan, ishlab chiqarishda hali ishlatilmagan. RAOS'da hozir odamsiz Kit uslubi asosiy. AI kadr ishlatilsa:
- opisaniya va Instagram'da AI belgisi qo'yiladi;
- kadrda matn, logo va o'qiladigan ekran generatsiya qilinmaydi, ular montajda qo'shiladi;
- RAOS ekrani faqat haqiqiy skrinshot bo'ladi.

## Tartib
1. Avval personajlar uchun reference rasm yaratiladi (bir xil yuz va kiyim saqlanishi uchun).
2. Keyin har sahna image-to-video: 4–5 s, 9:16.
3. Prompt inglizcha yoziladi, oxirida «No text, no logos».

## Personajlar (namuna, «Qaytib kelmagan mijoz»)
- **OWNER:** Uzbek man, ~40, short black hair, trimmed beard, navy polo shirt.
- **CASHIER:** Uzbek woman, ~25, dark hair in a low bun, green work vest over white shirt.
- **CUSTOMER:** Uzbek woman, ~35, burgundy coat, dark hair.
- **PLACE:** small modern mini-market in Tashkent, grocery shelves, light wooden checkout counter, warm daylight.

## Sahna promptlari (namuna)
- **S1:** Vertical 9:16, handheld close-up. A woman in a burgundy coat sets her full shopping basket on the floor next to a checkout queue, shakes her head and walks out through the glass door of a small Tashkent mini-market; the door bell swings. Photorealistic, natural daylight, shallow depth of field. No text, no logos.
- **S2:** Vertical 9:16, static shot. Checkout counter of the same mini-market. A young cashier in a green work vest types prices on a calculator and flips through a paper notebook searching for a price. Five customers wait in line; one checks her watch, another sighs. Photorealistic. No readable text.
- **S3:** Vertical 9:16, medium shot, slow push-in. The shop owner, an Uzbek man around 40 with a trimmed beard and navy polo, stands between grocery shelves watching the long queue, worried, rubbing his forehead. Photorealistic, warm light.
- **S4:** Vertical 9:16. Same checkout counter, bright morning. The same cashier scans products with a handheld barcode scanner, red laser visible, items move fast; she hands a bag to a customer and smiles; the line moves quickly. A monitor faces the cashier, its screen not visible to the camera. Photorealistic. No text.
- **S5:** Vertical 9:16. The woman in the burgundy coat enters the shop, pays quickly at the counter, takes her bag and smiles at the cashier. Photorealistic, warm, cheerful.
- **S6:** Vertical 9:16. The shop owner stands behind the counter, relaxed confident smile at the camera; customers move in the soft-focus background. Photorealistic. No text.

## Montaj
- Subtitrlar 3–5 so'zdan, katta.
- Musiqa ovozi 0.12–0.15, diktor gapirganda pasayadi (duck).
- S4 ga haqiqiy RAOS skrinshoti qo'yiladi (1,5 s).
- Oxirida end-card: logo + CTA.

## Fon rasmi uchun Gemini prompti (namuna, `gem2.py`)
```
photorealistic vertical smartphone photo, dark moody exposure, <obyekt>, no text, no faces.
Generate a VERTICAL PORTRAIT image, 9:16 aspect ratio.
```
