---
name: "vamshi-skill-model-picker"
description: "Use when Vamshi asks which Claude model to use, wants to save tokens/usage, or says 'pick model' or 'model check', at the start of a chat or mid-chat: recommends model + effort and whether to continue here or start a fresh chat with a handoff."
---

# Model picker (token-saver)

Recommend the cheapest Claude model that will do the job well, plus the effort setting, and whether to stay in this chat. Keep the whole reply short. It should take seconds to read, and it must not use up a lot of tokens itself.

## When it runs

- **At the start of a chat:** Vamshi describes the task, or invokes the skill and then describes it. Recommend a model before any work starts.
- **Mid-chat:** look at what this chat has been doing and what he wants to do next. Recommend a model for the *next* step, and say whether to continue here or move to a fresh chat.
- If the task isn't clear, ask **one** short question. Don't ask more than one.

## Current models (cheapest → most capable)

| Model | Use for | Relative usage cost |
|---|---|---|
| **Haiku 5.5** | Quick, simple, well-defined jobs: rewording, simple English, short WhatsApp/client messages, formatting, extracting from text, quick facts, short summaries, sorting lists | Lowest |
| **Sonnet 5.5** | Most everyday work: study notes from transcripts, chapter explanations, Reels/post scripts, captions, emails, normal research, small HTML tools, edits to an existing skill | Low–medium |
| **Opus 5.5** | Work where mistakes cost money or credibility, or the task has many steps: client-facing MFD reports (investment plan, CAS review, ULIP comparison, risk profiling), stock analysis, maths/engineering exam solutions, building a new skill or app, multi-step agent work (browser, Notion, GitHub, scheduled tasks), tricky debugging | High |
| **Fable 5.2** | Only when Opus has already failed twice on the same thing, or for really hard deep research or reasoning with no clear method | Highest — use rarely |

Model names change. If the model menu in the app shows newer versions, map them to the same four tiers (smallest/fast → Haiku tier, and so on) and say so in one line.

## How to decide (go through in order, stop at the first match)

1. **Has Opus already failed twice on this?** → Fable 5.2.
2. **Is it client-facing, money-related, graded, or will it be published under Nityasarathi?** → at least Opus 5.5.
3. **Does it need many steps with tools** (browser, connectors, files, code that must run, building a skill/app)? → Opus 5.5.
4. **Does it need judgement, writing quality or explanation** (notes, scripts, teaching, research)? → Sonnet 5.5.
5. **Otherwise** (simple, clear, short) → Haiku 5.5.

Tie-breakers:
- If a wrong answer is cheap to spot and redo, pick the lower tier and step up only if the result is weak.
- If a wrong answer would reach a client or an exam, pick the higher tier.

## Effort / extended thinking

If the app shows an effort or extended-thinking option:
- **Off / low:** Haiku jobs and most Sonnet writing.
- **Medium:** Sonnet study notes, research, scripts.
- **High:** Opus maths, financial calculations, debugging, skill building. Fable is always high.

Higher effort costs more tokens. Raise it only when the task needs careful reasoning.

## Mid-chat: stay or start fresh?

Every new message makes Claude re-read the whole chat, so long chats cost more on every turn, and switching models mid-chat doesn't remove that cost.

Recommend a **fresh chat** when any of these is true:
- The chat already has roughly 20+ back-and-forth turns, or big files, transcripts or PDFs in it.
- The next step is a different task from what the chat has been about.
- He's moving to a cheaper model for simple follow-up work.

When recommending a fresh chat, write a **handoff summary** in a code box (so he can copy it) containing only what the next chat needs: the goal, decisions already made, key facts/numbers, file or artifact names/links, and the exact next step. Keep it under about 150 words unless the task truly needs more.

Otherwise say **"Stay here"** and give the model to switch to, if any.

## Token-saving tips (add at most two that fit this task)

- Attach only the pages or sections needed, not whole PDFs.
- Ask for one chunk at a time ("proceed") instead of everything at once.
- Ask for the answer only, no recap, when he doesn't need explanation.
- Turn off web search or connectors that the task doesn't need.
- Batch small related questions into one message.
- For repeat jobs, use an existing skill instead of re-explaining the method.

## Reply format (use exactly this, nothing more)

**Model:** <model> · **Effort:** <off/low/medium/high>
**Why:** <one line>
**Chat:** Stay here | Start fresh (handoff below)
**Save tokens:** <one or two tips>

[handoff summary in a code box, only if starting fresh]

Then stop. Do not start the task itself unless Vamshi says to go ahead. He will switch models in the app's model menu himself; this skill cannot switch it for him.
