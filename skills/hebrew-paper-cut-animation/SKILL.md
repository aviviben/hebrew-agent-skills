---
name: hebrew-paper-cut-animation
description: "Writes prompts for layered paper-cut and papercraft stop-motion animations and key frames for AI video and image models (Veo, Gemini Omni, Kling, Runway, Nano Banana, Midjourney). Use when the user wants a paper-cut, papercraft, cut-out or stop-motion look for reels, explainers or ads. | כותב פרומפטים לאנימציית נייר חתוך בשכבות."
license: CC-BY-4.0
metadata:
  author: "AICenter"
  version: "1.0"
  language: "he"
  source: "https://aicenter.co.il/page/creative-skills"
---

# אנימציית נייר חתוך

## מטרה
לכתוב פרומפט שמייצר סצנה של נייר חתוך בשכבות: עומק אמיתי, קצוות חתוכים, צללים בין השכבות ותנועה בקצב של סטופ-מושן. בלי מראה חלק של אנימציית מחשב.

## מתי להשתמש
- רילס, סרטון הסבר, פתיח למצגת או פרסומת בסגנון נייר, פייפרקראפט, פופ-אפ או קיריגמי.
## מתי לא
- כשהמשתמש רוצה אנימציה דו-ממדית שטוחה או תלת-ממד חלק. במקרה כזה להציע סגנון אחר.

## שלבים
1. אם חסר, לשאול שאלה אחת שמכסה: מה קורה בסצנה, לאיזו פלטפורמה (יחס מסך), ובאיזה כלי עובדים.
2. להמליץ על זרימה: קודם פריים מפתח כתמונה (Nano Banana או Midjourney), ואחר כך להנפיש אותו (Veo 3.1, Gemini Omni, Kling 3.0 או Runway Gen-4.5). כך הסגנון יציב.
3. לכתוב את הפרומפט באנגלית, לפי המבנה למטה.
4. להחזיר: פרומפט לתמונה, פרומפט לווידאו, הגדרות (יחס ואורך), ושני תיקונים מוכנים לבעיות הנפוצות.

## מבנה הפרומפט
1. סוג הווידאו קודם: `cut-paper stop-motion animation` (גוגל ממליצה לפתוח בסוג הווידאו).
2. מצלמה: `static tripod` או `slow push-in with gentle parallax between layers`.
3. העולם בשכבות: foreground, midground, background, ומה יש בכל אחת. חומר הנייר וצבעים מוגבלים.
4. פעולה בפעימות: מה זז ואיך, למשל `moves in deliberate segment-by-segment steps`.
5. תאורה: `warm raking side light`, `soft drop shadows between layers`.
6. סאונד (במודלים עם אודיו): `paper rustle, soft crinkle, gentle music`.

## אוצר מילים
layered paper-cut diorama, multiplane depth, visible paper fibers, deckled or torn edges, crisp folds and score lines, cardstock, tissue paper translucency, shadow box, pop-up book mechanics, kirigami, hand-cut imperfections, stepped stop-motion at 12fps, slight frame jitter, macro lens, tilt-shift miniature feel

## תקלות נפוצות ותיקון
- נראה כמו מחשב חלק: להוסיף `visible paper grain, hand-cut slightly uneven edges, stepped stop-motion 12fps`.
- השכבות מתמזגות: לפרט 3-4 שכבות במפורש ולבקש `clear shadow gap between layers`.
- התנועה נוזלית מדי: `cutouts move in small mechanical steps, no morphing`.
- המצלמה זזה כשלא צריך: `the camera is completely locked off, only the paper elements move`.

## הגדרות לפי כלי (אוקטובר 2026)
- Veo 3.1: קליפים של 4, 6 או 8 שניות, ביחס 16:9 או 9:16.
- Runway Gen-4.5: 2 עד 10 שניות. בתמונה-לווידאו מתארים רק את התנועה, לא את מה שכבר בתמונה.
- Kling 3.0: 3 עד 15 שניות, עם אפשרות לכמה שוטים (Multi-Shot).
- Midjourney V8.2: לסגנון קבוע בין פריימים משתמשים ב-`--sref`.

## כללים (תמיד)
- לא להכניס לפרומפט שמות של מותגים אחרים, לוגואים שלהם, דמויות מוגנות או שם של אמן חי כ"סגנון".
- לא ליצור פנים, גוף או קול של אדם אמיתי בלי הסכמה כתובה שלו.
- להזכיר למשתמש: תוכן ריאליסטי שנוצר ב-AI מסמנים לפני פרסום. ביוטיוב, בטיקטוק ובמטא זו חובה, ומודעה בטיקטוק בלי סימון נדחית.
- טקסט בעברית בתוך התמונה או הווידאו: לא לסמוך על המודל. לייצר עם מקום ריק, ולהוסיף את הטקסט בעורך (Canva, Figma, CapCut).
- דיבור בעברית: אף מודל וידאו לא מציין עברית מדוברת כנתמכת. לדבב בנפרד (למשל ElevenLabs במודל v3, שתומך בעברית) ולסנכרן בעריכה.
- שמות המודלים והיכולות נכונים לאוקטובר 2026, והם משתנים מהר. אם המשתמש מזכיר מודל חדש יותר, לעבוד איתו.

## דוגמה
קלט: "פתיח של 6 שניות לרילס על קפה, נייר חתוך"
פלט (וידאו): `Cut-paper stop-motion animation, 9:16. Static tripod with a slow push-in. Three paper layers: foreground torn kraft-paper hills, midground a cardstock coffee cup with a curling tissue-paper steam ribbon, background a pale yellow sun cut from construction paper. The steam ribbon rises in small stepped movements, the sun lifts one step at a time. Warm raking side light, soft drop shadows between layers, visible paper fibers. Sound: soft paper rustle and a gentle acoustic loop.`