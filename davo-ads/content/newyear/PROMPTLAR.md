# Davo Delivery — Yangi yil videosi: AI generator uchun promptlar

**G'oya:** Davo kuryerining skuteridan sovg'a qutisi tushib qoladi. Kimdir uni ochadi, ichida Davo logosining 4 ta doirasi momiq qahramonlarga aylanib raqsga tushyapti. Oxirida ular birlashib Davo logosini hosil qiladi.

**Format:** 9:16 (vertikal), har bir klip 5 soniya. Jami 4 ta klip, oxirgi logo kadrini montajda o'zim qo'shaman.

**Reference rasmlar (generatorga "image reference" sifatida yuklang):**
- `ref-box.png`: Davo sovg'a qutisi (krem rang, pushti lenta, yon tomonida Davo logosi)
- `ref-chars.png`: 4 ta qahramon (sariq, pushti, binafsha, yashil-moviy; qorbobo qalpoqchasi, mitti pijama)

Har bir klipni kamida 2–3 marta generatsiya qiling, eng yaxshisini tanlaysiz. Promptlarni **inglizcha** kiriting, generatorlar inglizchani yaxshi tushunadi.

---

## Klip 1: Skuterdan quti tushadi (0–5 s)
*Reference: `ref-box.png`*

```
Cinematic night shot, snowy city street in Tashkent, soft falling snow, warm street lights and bokeh.
A delivery courier on a scooter with a big white delivery box on the back drives past the camera from left to right.
As the scooter hits a small bump, one cream-colored gift box with a pink ribbon bow falls off the back
and tumbles onto the snowy pavement toward the camera. Handheld phone footage feel, realistic,
shallow depth of field, 9:16 vertical, 5 seconds.
```

## Klip 2: Quti qorga dumalab to'xtaydi (5–10 s)
*Reference: `ref-box.png`*

```
Close-up, low angle on snowy pavement at night. A cream gift box with a pink ribbon bow and a colorful
rounded-square logo (four overlapping circles: yellow, pink, purple, teal, with a white cross in the center)
on its side rolls once and stops right in front of the camera. Snowflakes land on the box. Warm street light
from above, cinematic, realistic, 9:16 vertical, 5 seconds.
```

## Klip 3: Qo'l qutini ochadi, ichidan nur (10–15 s)
*Reference: `ref-box.png`*

```
Top-down view, a person's hand in a black coat sleeve reaches in and slowly opens the flaps of the cream gift box
with the pink ribbon on snowy ground at night. As the flaps open, a soft warm golden glow comes from inside the box.
Realistic, cinematic, handheld phone feel, 9:16 vertical, 5 seconds.
```

## Klip 4: Ichida 4 ta momiq qahramon raqsga tushadi (15–20 s) — eng muhim klip
*Reference: `ref-chars.png` (va iloji bo'lsa `ref-box.png`)*

```
Top-down view into an open cardboard gift box lined with a soft lavender blanket with little white clouds.
Inside, four tiny fluffy round pom-pom creatures with big glossy black eyes and rosy cheeks: one yellow,
one pink, one purple, one teal. Each wears a tiny red Santa hat and tiny pajamas. They are standing in a row
and happily dancing to music, bouncing, waving their little arms, swaying side to side, very cute.
Warm cozy light, realistic fur texture, Pixar-like charm but photoreal, 9:16 vertical, 5 seconds.
```

---

## Qaysi generator?
- **Kling AI** (klingai.com): eng yaxshi realistik harakat. "Image to Video" rejimida reference rasmni yuklang.
- **Hailuo / MiniMax** (hailuoai.video): bepul limiti katta, tez.
- **Google Veo** (Gemini ichida): sifatli, lekin limiti kam.

Agar desktopdagi generatoringiz boshqa bo'lsa, shu promptlarning o'zini ishlating. "Image to video" yoki "reference image" funksiyasi bo'lsa, rasmni albatta yuklang: shunda quti va qahramonlar brendga mos chiqadi.

## Generatsiyadan keyin
4 ta klipni (MP4) shu chatga yuboring. 30 MB dan katta bo'lsa, Google Drive'ga yuklab, havolasini oching. Men:
1. kliplarni bir-biriga ulayman: tezlik, o'tishlar, rang;
2. 5-kadrni o'zim qo'shaman: qahramonlar sakrab Davo logosini hosil qiladi, o'rtadan oq xoch chiqadi;
3. yozuv qo'yaman: **"Yangi yilingiz sog'-salomat o'tsin! — Davo Delivery"** va "Ilovani yuklab oling";
4. Yangi yil musiqasi va effekt tovushlarini qo'shaman (qor, quti tushishi, ochilish, sehrli "ding").
