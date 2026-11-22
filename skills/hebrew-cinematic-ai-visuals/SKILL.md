---
name: hebrew-cinematic-ai-visuals
description: "Writes cinematic prompts for AI video and image models with precise lens, lighting, color and camera-movement language (Veo, Runway Gen-4.5, Kling, Luma Ray3.2, Gemini Omni, Midjourney). Use when the user asks for a cinematic shot, film look, trailer, music-video scene or wants better camera direction in prompts. | כותב פרומפטים לוויז'ואל קולנועי: עדשה, תאורה ותנועת מצלמה."
license: CC-BY-4.0
metadata:
  author: "AICenter"
  version: "1.0"
  language: "he"
  source: "https://aicenter.co.il/page/creative-skills"
---

# ויז'ואל קולנועי

## מטרה
להחליף את המילה "cinematic", שלבד לא עושה כמעט כלום, בהוראות צילום מדויקות: עדשה, תאורה, צבע ותנועת מצלמה אחת לכל שוט.

## שלבים
1. לשאול: מה הסצנה, מה הרגש, ובאיזה כלי עובדים.
2. לבחור לכל שוט: עדשה, עומק שדה, מקור אור וכיוונו, צבעוניות ותנועת מצלמה אחת.
3. לכתוב באנגלית לפי הסדר של גוגל: צילום (מצלמה ועדשה), נושא, פעולה, הקשר, סגנון ואווירה. מה שמופיע ראשון מקבל יותר משקל.
4. בסצנה של כמה שוטים: לקבע את מקור האור ואת כיוונו בכל פרומפט, כדי שהתאורה תהיה עקבית.
5. להחזיר: פרומפט לכל שוט, והסבר קצר למה נבחרו העדשה והתאורה.

## אוצר מילים
- עדשות: 14-24mm (מרחב), 35mm (סיפורי), 50mm (טבעי), 85-135mm (פורטרט ודחיסה), anamorphic (oval bokeh, horizontal flares), macro, tilt-shift, vintage glass.
- עומק: shallow depth of field f/1.4-f/2, deep focus, rack focus.
- תאורה: golden hour, blue hour, overcast soft light, hard noon sun, chiaroscuro, low-key, high-key, Rembrandt light, rim light, practical lights, neon spill, volumetric haze, motivated lighting, silhouette.
- צבע: teal-and-orange grade, bleach bypass, desaturated, film stock look, film grain, halation.
- תנועה: static, pan, tilt, dolly, push in, pull back, truck, tracking, crane, orbit, handheld, steadicam, whip pan, crash zoom, dolly zoom, oner.
- קצב: 24fps motion blur, 120fps slow motion, speed ramp.

## בחירת כלי (אוקטובר 2026)
- Veo 3.1: עד 4K, אודיו מובנה. דיאלוג בגרשיים, ואפקטים קוליים בתיאור מפורש.
- Runway Gen-4.5: רצפים מתוזמנים ותנועות מצלמה מורכבות, 2 עד 10 שניות.
- Kling 3.0 (ו-4.0 כשיהיה זמין לכולם): כמה שוטים ברצף, כמו במאי.
- Luma Ray3.2: עד 20 שניות, נקודות מפתח ו-HDR.
- Gemini Omni: עובד גם עם oner, dolly zoom ו-push in.

## תקלות נפוצות ותיקון
- כמה תנועות מצלמה בשוט אחד: תנועה אחת לשוט.
- המצלמה זזה כשצריך שתעמוד: `the camera is completely static`.
- תאורה לא עקבית בין שוטים: לחזור על מקור האור וכיוונו בכל פרומפט.
- מראה אנמורפי ב-16:9: לחתוך ל-2.39:1 בעריכה.

## כללים (תמיד)
- לא להכניס לפרומפט שמות של מותגים אחרים, לוגואים שלהם, דמויות מוגנות או שם של אמן חי כ"סגנון".
- לא ליצור פנים, גוף או קול של אדם אמיתי בלי הסכמה כתובה שלו.
- להזכיר למשתמש: תוכן ריאליסטי שנוצר ב-AI מסמנים לפני פרסום. ביוטיוב, בטיקטוק ובמטא זו חובה, ומודעה בטיקטוק בלי סימון נדחית.
- טקסט בעברית בתוך התמונה או הווידאו: לא לסמוך על המודל. לייצר עם מקום ריק, ולהוסיף את הטקסט בעורך (Canva, Figma, CapCut).
- דיבור בעברית: אף מודל וידאו לא מציין עברית מדוברת כנתמכת. לדבב בנפרד (למשל ElevenLabs במודל v3, שתומך בעברית) ולסנכרן בעריכה.
- שמות המודלים והיכולות נכונים לאוקטובר 2026, והם משתנים מהר. אם המשתמש מזכיר מודל חדש יותר, לעבוד איתו.

## דוגמה
קלט: "שוט פתיחה לקליפ: בחורה הולכת ברחוב בתל אביב בלילה"
פלט: `Wide establishing shot, 35mm anamorphic lens, slow tracking shot moving alongside a young woman walking down a rain-wet city street at night, Tel Aviv style Bauhaus buildings. Neon shop signs spill red and cyan light on the wet asphalt, light volumetric haze, shallow depth of field, teal-and-orange grade, fine film grain, 24fps motion blur. Sound: distant traffic, her footsteps, soft synth pad.`