---
name: hebrew-editorial-collage-explainer
description: "Writes prompts for editorial mixed-media collage explainer animations (archival-style cutouts, paper textures, highlighter marks, hand-drawn arrows, animated map routes) for Nano Banana, GPT Image, Veo, Gemini Omni and Runway. Use when the user wants a journalistic explainer video look, collage animation or an animated map story. | כותב פרומפטים לאנימציית הסבר בסגנון קולאז' עיתונאי."
license: CC-BY-4.0
metadata:
  author: "AICenter"
  version: "1.0"
  language: "he"
  source: "https://aicenter.co.il/page/creative-skills"
---

# אנימציית הסבר בסגנון קולאז' עיתונאי

## מטרה
לבנות סרטון הסבר בסגנון קולאז' עיתונאי: גזורי תמונות בשחור-לבן, נייר עיתון, סימון מרקר, חיצים בכתב יד ומפות עם קו שנמתח. בונים את הסרטון בשכבות כדי שיהיה קל לערוך.

## מתי להשתמש
- סרטון שמסביר נושא, תהליך, היסטוריה של עסק, או מסלול על מפה.

## הכלל החשוב: לא לזייף ארכיון
"תמונת ארכיון" שנוצרה ב-AI ונראית אמיתית פוגעת באמינות, ואם היא מציגה אירוע אמיתי היא מטעה. לכן:
- לאירועים ולאנשים אמיתיים: להשתמש בחומרי ארכיון אמיתיים עם רישיון.
- ל-AI: רקעים, טקסטורות, איורים וסמלים, שמסומנים כאיור.
- מפות: לייצר את המפה בכלי מפות אמיתי, ולהשתמש ב-AI רק לטקסטורה ולהנפשה.

## שלבים
1. לשאול: מה הנושא, מה המסר בשורה אחת, אורך ופלטפורמה.
2. לחלק לסצנות של 4-8 שניות, ולכל סצנה מסר אחד.
3. לכל סצנה לבנות 3 שכבות: רקע (נייר או מפה), גזורים, וסימונים (מרקר, חיצים, הדגשה).
4. לכתוב פרומפט לתמונת הלוח (Nano Banana, או GPT Image עם רקע שקוף לשכבות), ואז פרומפט להנפשה (Veo 3.1, Gemini Omni או Runway Gen-4.5).
5. לכתוב את התנועה בפעימות, לדוגמה: "הקו נמתח מתל אביב לירושלים במשך 2 שניות, ואז עיגול מרקר מקיף את העיר".

## אוצר מילים
editorial mixed-media collage, halftone photo cutouts with hand-cut white borders, torn paper edges, kraft and newsprint texture, paper grain, yellow highlighter swipe, hand-drawn marker circles and arrows, red pen annotations, masking tape, paper clips, map with a route line drawing on, pins, 2.5D parallax on cutouts, stop-motion slide-ins, flat lay on a desk, limited palette (off-white, black, one accent color)

## תקלות נפוצות ותיקון
- הגזורים "נמסים" זה לתוך זה: `cutouts slide in with stop-motion steps, no morphing`.
- כותרות בעברית משובשות: לייצר בלי טקסט, ולהוסיף כותרות בעורך.
- יותר מדי צבעים: לקבוע פלטה של שלושה צבעים בכל פרומפט.
- תנועת מצלמה מבולבלת: תנועה אחת לסצנה (push-in או parallax).

## כללים (תמיד)
- לא להכניס לפרומפט שמות של מותגים אחרים, לוגואים שלהם, דמויות מוגנות או שם של אמן חי כ"סגנון".
- לא ליצור פנים, גוף או קול של אדם אמיתי בלי הסכמה כתובה שלו.
- להזכיר למשתמש: תוכן ריאליסטי שנוצר ב-AI מסמנים לפני פרסום. ביוטיוב, בטיקטוק ובמטא זו חובה, ומודעה בטיקטוק בלי סימון נדחית.
- טקסט בעברית בתוך התמונה או הווידאו: לא לסמוך על המודל. לייצר עם מקום ריק, ולהוסיף את הטקסט בעורך (Canva, Figma, CapCut).
- דיבור בעברית: אף מודל וידאו לא מציין עברית מדוברת כנתמכת. לדבב בנפרד (למשל ElevenLabs במודל v3, שתומך בעברית) ולסנכרן בעריכה.
- שמות המודלים והיכולות נכונים לאוקטובר 2026, והם משתנים מהר. אם המשתמש מזכיר מודל חדש יותר, לעבוד איתו.

## דוגמה
קלט: "סצנה על איך מתחיל משלוח מהמחסן ללקוח"
פלט (לוח): `Editorial mixed-media collage on off-white newsprint paper, 16:9. A halftone black-and-white cutout of a cardboard box with a hand-cut white border sits left of center, a strip of masking tape on its corner. A hand-drawn red marker arrow curves to the right edge. Yellow highlighter swipe across empty space at the top for a headline. Palette: off-white, black, one red accent. Visible paper grain.`
פלט (הנפשה): `The box cutout slides in from the left in three stop-motion steps, then the red arrow draws itself left to right over 2 seconds. Gentle push-in. Sound: paper slide and a marker squeak.`