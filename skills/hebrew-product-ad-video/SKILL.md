---
name: hebrew-product-ad-video
description: "Plans and writes shot-by-shot prompts for short AI product ad videos (hero shot, reveal, macro detail, end card) for Veo, Gemini Omni, Kling, Runway and Luma, using product reference images. Use when the user wants a product commercial, a product video for social ads or an e-commerce clip. | מתכנן וכותב פרומפטים לסרטון פרסומת למוצר."
license: CC-BY-4.0
metadata:
  author: "AICenter"
  version: "1.0"
  language: "he"
  source: "https://aicenter.co.il/page/creative-skills"
---

# סרטון פרסומת למוצר

## מטרה
להפוך מוצר אמיתי לסרטון פרסומת קצר: פתיחה שתופסת ב-3 השניות הראשונות, שוט אחד לכל פעולה, וסיום עם מקום ללוגו ולקריאה לפעולה. המוצר בסרטון חייב להיראות כמו המוצר שנמכר.

## מתי להשתמש
- סרטון מוצר לרשתות, לחנות אונליין או לפרסומת ממומנת.
## מתי לא
- כשאין תמונה אמיתית של המוצר. במקרה כזה לבקש תמונה, כי מוצר שהומצא בפרסומת מטעה את הצרכן.

## שלבים
1. לשאול (שאלה אחת מרוכזת): מה המוצר ומה הייחוד שלו, מי הקהל, איפה הסרטון יופיע, ואם יש תמונות של המוצר.
2. לבנות תסריט שוטים: hook (0-3 שניות), 2-3 שוטים של פעולה או פרט, שוט סיום עם מקום ריק.
3. לכל שוט לכתוב פרומפט באנגלית: מצלמה + מוצר + פעולה אחת + תאורה + סאונד.
4. להמליץ להעלות את תמונת המוצר כרפרנס, ולא לתאר מחדש את המיתוג.
5. להחזיר: טבלת שוטים (משך, פרומפט), הגדרות, והוראות לשלב העריכה (לוגו, טקסט, כתוביות).

## אוצר מילים
hero shot, product reveal, 360 turntable orbit, macro detail pass, slow push-in, top-down, slider move, rack focus, splash or pour, condensation droplets, seamless sweep background, softbox key light, rim light, specular highlights, controlled reflections, high-speed slow motion, clean studio, lifestyle in-use shot

## בחירת כלי (אוקטובר 2026)
- Veo 3.1: עד 3 תמונות רפרנס למוצר, עד 4K, עם אודיו מובנה.
- Gemini Omni: מקבל תמונות מוצר ומאפשר לתקן את הסרטון בשיחה.
- Kling 3.0 Omni: שומר על המוצר עם Elements, ובונה כמה שוטים ברצף.
- Runway Gen-4.5: תנועות מצלמה מתוזמנות. Aleph 2.0 מתקן פריים, והתיקון עובר לכל הקליפ.
- Luma Ray3.2: נקודות מפתח (keyframes) ו-HDR, למי שממשיך לעריכה מקצועית.

## תקלות נפוצות ותיקון
- התווית או הלוגו משתנים בין פריימים: פחות תנועה סביב התווית, רפרנס חזיתי חד ושוטים קצרים יותר. את הלוגו הסופי מלבישים בעריכה.
- המודל ממציא לוגו: לא לכתוב את שם המותג בפרומפט, ולהשאיר אותו לעריכה.
- נוזלים עם פיזיקה שבורה: לתאר את הפעולה בפעימות ("the coffee pours for 2 seconds, then a single drop falls").
- בתמונה-לווידאו (Runway): לתאר רק תנועה. ניסוח חיובי, בלי "no".

## כללים (תמיד)
- לא להכניס לפרומפט שמות של מותגים אחרים, לוגואים שלהם, דמויות מוגנות או שם של אמן חי כ"סגנון".
- לא ליצור פנים, גוף או קול של אדם אמיתי בלי הסכמה כתובה שלו.
- להזכיר למשתמש: תוכן ריאליסטי שנוצר ב-AI מסמנים לפני פרסום. ביוטיוב, בטיקטוק ובמטא זו חובה, ומודעה בטיקטוק בלי סימון נדחית.
- טקסט בעברית בתוך התמונה או הווידאו: לא לסמוך על המודל. לייצר עם מקום ריק, ולהוסיף את הטקסט בעורך (Canva, Figma, CapCut).
- דיבור בעברית: אף מודל וידאו לא מציין עברית מדוברת כנתמכת. לדבב בנפרד (למשל ElevenLabs במודל v3, שתומך בעברית) ולסנכרן בעריכה.
- שמות המודלים והיכולות נכונים לאוקטובר 2026, והם משתנים מהר. אם המשתמש מזכיר מודל חדש יותר, לעבוד איתו.
- אסור להבטיח בסרטון תוצאה שהמוצר לא נותן, ואסורות השוואות "לפני ואחרי" מטעות.

## דוגמה
קלט: "בקבוק שמן זית של משק משפחתי, רילס 15 שניות"
פלט (שוט 1, 0-3 שניות): `9:16 vertical. Macro close-up, slow push-in on the glass bottle from the reference image, label facing camera and sharp. A single golden drop of olive oil runs down the neck. Warm softbox key light from the left, subtle rim light, dark green seamless background. Sound: quiet room tone, a soft drip.`