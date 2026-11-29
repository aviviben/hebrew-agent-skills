# Hebrew Agent Skills

**24 free skills that teach AI coding agents and assistants to work well in Hebrew**: right-to-left documents and
websites, Hebrew business writing, customer replies, Israeli legal requirements for websites, video and content creation.

<div dir="rtl">

**24 סקילים חינמיים בעברית** בפורמט הפתוח Agent Skills. כל סקיל הוא תיקייה עם קובץ `SKILL.md` שמלמד כלי AI לבצע משימה אחת היטב, בעברית תקינה ומימין לשמאל.

</div>

Maintained by [AICenter](https://aicenter.co.il), a Hebrew guide to AI tools. Each skill has a page with the full text
at [aicenter.co.il/skill](https://aicenter.co.il/skill).

## Why this exists

Most skills and prompt libraries are written in English, for English output. Models asked to work in Hebrew tend to
translate English habits: left-to-right layouts mirrored by hand, fonts without Hebrew glyphs, punctuation that jumps
to the wrong side, marketing phrases translated word for word, and legal assumptions that do not hold in Israel.
These skills encode the Hebrew-specific knowledge once, so every run starts from it.

## The skills

| Area | Skill | Hebrew name | License |
|---|---|---|---|
| Business | [`hebrew-price-quote`](skills/hebrew-price-quote/SKILL.md) | <span dir="rtl">הצעת מחיר מקצועית בעברית</span> | MIT |
| Development | [`hebrew-verify-loop`](skills/hebrew-verify-loop/SKILL.md) | <span dir="rtl">לולאת אימות לפני "סיימתי"</span> | MIT |
| Content creation | [`hebrew-ai-product-photography`](skills/hebrew-ai-product-photography/SKILL.md) | <span dir="rtl">צילומי מוצר עם AI</span> | CC-BY-4.0 |
| Content creation | [`hebrew-cinematic-ai-visuals`](skills/hebrew-cinematic-ai-visuals/SKILL.md) | <span dir="rtl">ויז'ואל קולנועי</span> | CC-BY-4.0 |
| Content creation | [`hebrew-consistent-ai-characters`](skills/hebrew-consistent-ai-characters/SKILL.md) | <span dir="rtl">דמויות AI עקביות</span> | CC-BY-4.0 |
| Content creation | [`hebrew-editorial-collage-explainer`](skills/hebrew-editorial-collage-explainer/SKILL.md) | <span dir="rtl">אנימציית הסבר בסגנון קולאז' עיתונאי</span> | CC-BY-4.0 |
| Content creation | [`hebrew-paper-cut-animation`](skills/hebrew-paper-cut-animation/SKILL.md) | <span dir="rtl">אנימציית נייר חתוך</span> | CC-BY-4.0 |
| Content creation | [`hebrew-product-ad-video`](skills/hebrew-product-ad-video/SKILL.md) | <span dir="rtl">סרטון פרסומת למוצר</span> | CC-BY-4.0 |
| Content creation | [`hebrew-social-ad-creatives`](skills/hebrew-social-ad-creatives/SKILL.md) | <span dir="rtl">קריאייטיב למודעות ברשתות</span> | CC-BY-4.0 |
| Content creation | [`hebrew-ugc-brand-content`](skills/hebrew-ugc-brand-content/SKILL.md) | <span dir="rtl">תוכן אותנטי למותגים (UGC עם AI)</span> | CC-BY-4.0 |
| Customer service | [`hebrew-review-replies`](skills/hebrew-review-replies/SKILL.md) | <span dir="rtl">תגובות לביקורות לקוחות</span> | CC-BY-4.0 |
| Customer service | [`hebrew-whatsapp-service`](skills/hebrew-whatsapp-service/SKILL.md) | <span dir="rtl">מענה ללקוחות בווטסאפ</span> | CC-BY-4.0 |
| Documents | [`hebrew-rtl-documents`](skills/hebrew-rtl-documents/SKILL.md) | <span dir="rtl">מסמכים בעברית שנראים נכון (RTL)</span> | MIT |
| Education | [`hebrew-lesson-plan`](skills/hebrew-lesson-plan/SKILL.md) | <span dir="rtl">מערך שיעור</span> | CC-BY-4.0 |
| Marketing | [`hebrew-social-post`](skills/hebrew-social-post/SKILL.md) | <span dir="rtl">פוסט לעסק ברשתות החברתיות</span> | MIT |
| Office | [`hebrew-job-post`](skills/hebrew-job-post/SKILL.md) | <span dir="rtl">מודעת דרושים</span> | CC-BY-4.0 |
| Office | [`hebrew-meeting-summary`](skills/hebrew-meeting-summary/SKILL.md) | <span dir="rtl">סיכום פגישה בעברית</span> | MIT |
| Office | [`hebrew-presentation-outline`](skills/hebrew-presentation-outline/SKILL.md) | <span dir="rtl">מבנה מצגת</span> | CC-BY-4.0 |
| Video | [`hebrew-motion-studio`](skills/hebrew-motion-studio/SKILL.md) | <span dir="rtl">סטודיו וידאו בעברית</span> | MIT |
| Video | [`hebrew-video-watch`](skills/hebrew-video-watch/SKILL.md) | <span dir="rtl">צפייה בסרטון ולמידה ממנו</span> | MIT |
| Web | [`hebrew-site-requirements`](skills/hebrew-site-requirements/SKILL.md) | <span dir="rtl">דרישות לפני בניית אתר לעסק בישראל</span> | CC-BY-4.0 |
| Web | [`hebrew-web-design`](skills/hebrew-web-design/SKILL.md) | <span dir="rtl">עיצוב אתר בעברית שלא נראה כמו תבנית</span> | CC-BY-4.0 |
| Writing | [`hebrew-business-email`](skills/hebrew-business-email/SKILL.md) | <span dir="rtl">מייל עסקי בעברית</span> | MIT |
| Writing | [`hebrew-proofreading`](skills/hebrew-proofreading/SKILL.md) | <span dir="rtl">הגהה ועריכה לשונית בעברית</span> | MIT |

## Install

The skills follow the open [Agent Skills](https://agentskills.io/specification) format: a folder with a `SKILL.md`
(YAML front matter with `name` and `description`, then instructions). Copy the folders you want into the skills
directory of your tool.

**Claude Code** (personal skills, available in every project):

```bash
git clone https://github.com/aviviben/hebrew-agent-skills.git
cp -r hebrew-agent-skills/skills/hebrew-rtl-documents ~/.claude/skills/
```

For one project only, copy into `.claude/skills/` inside the project. In the Claude apps, zip a skill folder and
upload it under Settings, Capabilities, Skills. Other tools that read `SKILL.md` folders work the same way.

## What a skill here looks like

- A description in English and Hebrew, so the agent picks the skill up from a request in either language.
- When to use it and when not to.
- A step-by-step process, with the checks that Hebrew output needs (direction, mixed Hebrew and English, numbers,
  phone numbers, dates in Israeli order).
- Hard rules: no invented facts, no result promises, and a note where a human or a lawyer has to decide.

Three of the skills run commands on your computer (`hebrew-video-watch` uses yt-dlp and ffmpeg, `hebrew-motion-studio`
renders video, and `hebrew-verify-loop` ships an optional Stop hook script that it installs only after you approve).
Read them before installing, as you would with any skill.

## Contributing

Corrections and new skills are welcome, especially from people who write, design or build in Hebrew for a living.

1. Open an issue that says what goes wrong today when a model does the task in Hebrew.
2. Keep one task per skill, and keep `SKILL.md` under about 500 lines; longer reference material goes in `references/`.
3. Write the instructions in Hebrew and the front matter description in both languages.
4. State facts you can source (a law, a standard, a spec), and say what was checked and when.

## License

Each skill names its license in its front matter: MIT or CC BY 4.0. See [LICENSE.md](LICENSE.md).

The skills are information, not legal advice. Laws and standards change; the skills say when they were checked.
