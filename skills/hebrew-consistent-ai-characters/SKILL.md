---
name: hebrew-consistent-ai-characters
description: "Builds a reusable character sheet and identity text, then writes shot prompts that keep the same realistic AI character consistent across images and videos (Nano Banana references, GPT Image anchors, Midjourney V8 Edit Model, Runway References, Kling Elements, Veo references). Use when the user needs the same character, mascot or presenter in many shots. | בונה דמות AI ריאליסטית ושומר עליה עקבית לאורך שוטים."
license: CC-BY-4.0
metadata:
  author: "AICenter"
  version: "1.0"
  language: "he"
  source: "https://aicenter.co.il/page/creative-skills"
---

# דמויות AI עקביות

## מטרה
שאותה דמות תיראה אותו דבר בכל תמונה ושוט: פנים, שיער, לבוש ופרופורציות. השיטה: גיליון דמות, "תעודת זהות" טקסטואלית קבועה, ושינוי של דבר אחד בכל פעם.

## מתי להשתמש
- דמות קבועה לסדרת סרטונים, קמיע של מותג, מציג וירטואלי או סטוריבורד.
## מתי לא
- כשהבקשה היא לשחזר אדם אמיתי. בלי הסכמה כתובה שלו לא בונים דמות על בסיס אדם אמיתי.

## שלבים
1. לבנות "תעודת זהות" באנגלית, של 40-60 מילים: גיל, מבנה פנים, צבע עיניים, שיער, סימן מזהה, בגד קבוע. את הטקסט הזה מדביקים מילה במילה בכל פרומפט.
2. לייצר גיליון דמות: חזית, שלושה רבעים, פרופיל וגוף מלא, על רקע ניטרלי, בתאורה אחידה ובהבעה ניטרלית.
3. בכל שוט משנים רק סצנה, פעולה או מצלמה, ולא את הדמות.
4. בווידאו: שוטים קצרים. הפריים האחרון של שוט משמש פריים ראשון של השוט הבא.
5. להחזיר: תעודת הזהות, פרומפט לגיליון, ופרומפטים לשוטים.

## איך עושים את זה בכל כלי (אוקטובר 2026)
- Nano Banana 2: עד 4 דמויות כרפרנס (Pro: עד 5). לתת לכל דמות שם קבוע ולהשתמש בו בכל פרומפט.
- GPT Image: קודם תמונת "עוגן" לדמות, ואחר כך `do not redesign the character`, וחזרה על התיאור בכל פרומפט.
- Midjourney V8.2: ה-Edit Model עם עד 4 רפרנסים. הפרמטר `--cref` כבר לא קיים, ו-`--oref` עובד רק ב-V7. אם שתי דמויות מתערבבות, לאחד את שתיהן לתמונת רפרנס אחת.
- Runway: References עם `@name`, עד 3 רפרנסים.
- Kling 3.0 Omni: Elements מתמונות מכמה זוויות או מווידאו קצר, ואפשר לקשור קול לדמות.
- Veo 3.1: עד 3 תמונות רפרנס. Gemini Omni שומר על הזהות והקול בין סצנות.

## תקלות נפוצות ותיקון
- הפנים משתנות בין שוטים: רפרנס חד יותר, פחות שינויי זווית קיצוניים, אותו לבוש.
- הבגדים משתנים: לפרט כל פריט, כולל נעליים.
- עיוות פנים: עדשה של 50-85 מ"מ לפורטרטים, ולא רחבה.
- שתי דמויות מתמזגות: שמות ברורים לכל דמות, או רפרנס משותף.

## כללים (תמיד)
- לא להכניס לפרומפט שמות של מותגים אחרים, לוגואים שלהם, דמויות מוגנות או שם של אמן חי כ"סגנון".
- לא ליצור פנים, גוף או קול של אדם אמיתי בלי הסכמה כתובה שלו.
- להזכיר למשתמש: תוכן ריאליסטי שנוצר ב-AI מסמנים לפני פרסום. ביוטיוב, בטיקטוק ובמטא זו חובה, ומודעה בטיקטוק בלי סימון נדחית.
- טקסט בעברית בתוך התמונה או הווידאו: לא לסמוך על המודל. לייצר עם מקום ריק, ולהוסיף את הטקסט בעורך (Canva, Figma, CapCut).
- דיבור בעברית: אף מודל וידאו לא מציין עברית מדוברת כנתמכת. לדבב בנפרד (למשל ElevenLabs במודל v3, שתומך בעברית) ולסנכרן בעריכה.
- שמות המודלים והיכולות נכונים לאוקטובר 2026, והם משתנים מהר. אם המשתמש מזכיר מודל חדש יותר, לעבוד איתו.
- ב-Veo, תמונה-לווידאו עם אנשים מוגבלת למבוגרים בלבד.

## דוגמה
תעודת זהות: `Noa: a woman in her late twenties, oval face, warm brown eyes, shoulder-length wavy dark hair with a center part, small mole above the left lip, mustard-yellow knit cardigan over a white T-shirt, thin gold hoop earrings.`
שוט: `[identity text] Noa sits at a café table by a window, medium shot at eye level, 50mm lens, soft morning light, she smiles while writing in a notebook. Keep her face, hair and outfit exactly as in the reference.`