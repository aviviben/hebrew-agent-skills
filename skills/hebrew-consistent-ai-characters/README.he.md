# התקנת הסקיל hebrew-consistent-ai-characters

נוצר במחולל הסקילים של AICenter: https://aicenter.co.il/generator/skill-generator

## Claude (אתר ואפליקציה)
הגדרות > Capabilities > להפעיל Code execution. אחר כך Customize > Skills > + > Upload a skill, ולבחור את קובץ ה-ZIP כמו שהוא.

## Claude Code
להעביר את התיקייה hebrew-consistent-ai-characters אל ~/.claude/skills/ (לכל הפרויקטים) או אל .claude/skills/ בפרויקט.

## ChatGPT ו-Codex
Codex: להעביר את התיקייה אל ~/.agents/skills/ ולהפעיל ב-$hebrew-consistent-ai-characters. ב-ChatGPT סקילים זמינים כרגע בתוכניות עבודה.

## Gemini
באפליקציה: Settings > Skills > Upload ולבחור את ה-ZIP. ב-CLI: להעביר את התיקייה אל ~/.agents/skills/.

## Cursor, GitHub Copilot, Windsurf
בפרויקט: .agents/skills/hebrew-consistent-ai-characters/ (Copilot קורא גם .github/skills). אישי: ~/.agents/skills/.
