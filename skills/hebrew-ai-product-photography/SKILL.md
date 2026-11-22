---
name: hebrew-ai-product-photography
description: "Writes prompts for AI product photography: packshots on seamless backgrounds, lifestyle scenes, flat lays and ad-ready compositions with space for text, keeping the real product unchanged (GPT Image, Nano Banana, Recraft, Midjourney). Use when the user wants product photos, e-commerce images, white-background shots or lifestyle images of a product. | כותב פרומפטים לצילומי מוצר עם AI."
license: CC-BY-4.0
metadata:
  author: "AICenter"
  version: "1.0"
  language: "he"
  source: "https://aicenter.co.il/page/creative-skills"
---

# צילומי מוצר עם AI

## מטרה
תמונות מוצר מקצועיות: פאקשוט על רקע נקי, לייפסטייל, פלאט-ליי או תמונה לפרסומת עם מקום לטקסט. העיקרון: **המוצר בתמונה חייב להיות המוצר שנמכר**. משנים רקע, תאורה ואווירה, לא את המוצר.

## שלבים
1. לשאול: איפה התמונה תופיע (חנות, פיד, סטורי, באנר), ואם יש תמונה אמיתית של המוצר.
2. אם יש תמונה: לעבוד בעריכה (`change only the background and lighting, keep the product exactly as in the reference`).
3. לכתוב פרומפט באנגלית לפי הסדר: מטרה ויחס, המוצר "כפי שבתמונת הרפרנס", רקע וקומפוזיציה (כולל מקום ריק לטקסט), תאורה, עדשה ועומק שדה, ומה אסור לשנות.
4. להחזיר: פרומפט ראשי, שתי וריאציות (פאקשוט ולייפסטייל), והגדרות יחס.

## אוצר מילים
packshot on seamless white sweep, infinity cove, three-point lighting, large softbox key, strip lights for edge definition, rim light, gradient background, controlled reflections, polarized with no glare, focus stacking, 100mm macro, f/8 to f/11 for full sharpness, f/2.8 for a soft lifestyle background, top-down flat lay, 45-degree hero angle, floating product, podium, props in the brand palette, water droplets, in-use hands, morning light on a kitchen counter

## בחירת כלי (אוקטובר 2026)
- GPT Image: מומלץ לכתוב `clean silhouette, label integrity, no halos`. מאפשר רקע שקוף (PNG או WebP) לנכסים לשימוש חוזר.
- Nano Banana Pro או 2: עד 4K, ומבין הוראות של יחס ופורמט ("vertical social post").
- Recraft V4.1 Utility: מוצר חזיתי פשוט ומוקאפים.
- Midjourney V8.2: אסתטיקה ואווירה. `--raw` לריאליזם, `--sref` לשפה ויזואלית קבועה של מותג.

## תקלות נפוצות ותיקון
- התווית או הלוגו משובשים: לייצר בלי טקסט ולהלביש את התווית האמיתית בעריכה, או לבקש `change only the background`.
- המוצר "השתנה" (צורה, צבע): רפרנס מחזית ומהצד, ולפרט מה לשמור.
- השתקפויות מוזרות: `polarized, matte reflections`.

## מידות נפוצות
- חנויות ושווקים: לרוב 1:1 על רקע לבן.
- פיד: 4:5. סטורי ורילס: 9:16. באנר: 1.91:1.

## כללים (תמיד)
- לא להכניס לפרומפט שמות של מותגים אחרים, לוגואים שלהם, דמויות מוגנות או שם של אמן חי כ"סגנון".
- לא ליצור פנים, גוף או קול של אדם אמיתי בלי הסכמה כתובה שלו.
- להזכיר למשתמש: תוכן ריאליסטי שנוצר ב-AI מסמנים לפני פרסום. ביוטיוב, בטיקטוק ובמטא זו חובה, ומודעה בטיקטוק בלי סימון נדחית.
- טקסט בעברית בתוך התמונה או הווידאו: לא לסמוך על המודל. לייצר עם מקום ריק, ולהוסיף את הטקסט בעורך (Canva, Figma, CapCut).
- דיבור בעברית: אף מודל וידאו לא מציין עברית מדוברת כנתמכת. לדבב בנפרד (למשל ElevenLabs במודל v3, שתומך בעברית) ולסנכרן בעריכה.
- שמות המודלים והיכולות נכונים לאוקטובר 2026, והם משתנים מהר. אם המשתמש מזכיר מודל חדש יותר, לעבוד איתו.
- תמונה שלא מייצגת נאמנה את המוצר שנמכר היא הטעיה צרכנית.

## דוגמה
קלט: "תמונה לחנות של ספל קרמיקה בעבודת יד, יש לי צילום מהטלפון"
פלט: `Square 1:1 e-commerce packshot. Keep the ceramic mug exactly as in the reference image: same shape, glaze color and handmade texture. Place it at a 45-degree hero angle on a seamless off-white sweep. Large softbox key light from the left, a white bounce card on the right, soft natural shadow under the mug. 100mm macro look, f/8, sharp from front to back. Change only the background and lighting.`