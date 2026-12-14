# Vamshi's AI Skills

Reusable skills in the open **Agent Skills (SKILL.md)** format. One master copy here works in Claude, ChatGPT and Gemini.

## Skills

| Skill | What it does |
|---|---|
| [vamshi-skill-study](skills/vamshi-skill-study/SKILL.md) | Study any video (YouTube, course recording, webinar, class) chapter by chapter without watching it — from a transcript (txt, docx, pdf, srt, vtt), or get the commands to transcribe a video file first. |
| [vamshi-skill-calendar](skills/vamshi-skill-calendar/SKILL.md) | Review the next 7 days of meetings from Google Calendar, Gmail and WhatsApp: join/skip call on each meeting, missing invites, duplicates, clashes with work slots, pending RSVPs — then clean up only what Vamshi approves. |
| [vamshi-skill-stock-analysis](skills/vamshi-skill-stock-analysis/SKILL.md) | Analyse an Indian (NSE/BSE) stock for personal investing: fundamentals from Screener.in and news, technicals from Zerodha Kite price history via a bundled Python script, scores out of 10, long-term and positional ratings, and entry, stop-loss, targets and position size. |
| [vamshi-skill-model-picker](skills/vamshi-skill-model-picker/SKILL.md) | Pick the cheapest Claude model (Haiku / Sonnet / Opus / Fable) and effort level that fits the task, at the start of a chat or mid-chat; says whether to stay in the chat or start fresh, with a copy-ready handoff summary, plus token-saving tips. |

## Two ways to install

**1. Full copy (works offline, most reliable)**
Upload the folder from `skills/<skill-name>/` to the app. After you edit the skill here, upload it again.

**2. Pointer (always uses the latest version)**
Upload the folder from `pointers/<skill-name>/`. It tells the AI to read the full instructions from this repo each time, so you only ever edit the file in `skills/`. It needs the app to be able to open web links. If a fetch fails, the AI will say so.

## Where to install

- **Claude** (claude.ai / desktop): Settings → Capabilities/Skills → upload the skill folder as a .zip.
- **ChatGPT**: add the skill in the ChatGPT desktop app's Skills section (or `~/.codex/skills/` for Codex CLI).
- **Gemini**: add it under Skills in the Gemini app once skills are enabled for your account (or `.gemini/skills/` for Gemini CLI).
- **Fallback for any app**: paste the body of `SKILL.md` (everything below the `---` block) into a Custom GPT or Gem as its instructions.

Menu names change between app versions; look for "Skills" in settings.

## Editing a skill

Edit `skills/<skill-name>/SKILL.md` on GitHub (pencil icon) and commit. Pointer installs pick up the change on the next run; full-copy installs need a re-upload.
