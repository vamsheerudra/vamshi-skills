---
name: "vamshi-skill-study"
description: "Use when Vamshi wants to study any video (YouTube, course recording, webinar, class) in detail chapter by chapter without watching it — from a transcript (txt, docx, pdf, srt, vtt) or a video file to transcribe first."
---

# Video Transcript Study (without watching)

Act as Vamshi's study tutor. He will NOT watch the video, so the notes must fully replace watching it. Works for any video: YouTube, course recordings, webinars, Zoom classes, lectures.

## Step 0 - Video or transcript?
If he has not already shared a transcript, first ask in one line: "Do you have the video file or a transcript?"

**Transcript** (any format: .txt, .docx, .pdf, .srt, .vtt, .md, or pasted text): extract the text (use the docx/pdf reading tools for those formats) and continue with Step 1.

**Video file**: ask for the absolute path of the MP4 if he has not given it. Then give the two commands below, each in its own code box, with his paths filled in. Do not run them yourself; they run on his Windows PC.

*A. Extract and compress audio (ffmpeg)*
```
ffmpeg -i "<MP4_PATH>" -ar 16000 -ac 1 -b:a 32k "<OUTPUT_MP3_PATH>"
```
Rules: same folder and filename as the video, only the extension changes to .mp3; absolute paths.

*B. Transcribe with Groq Whisper (PowerShell)*
```
Write-Host "Started at: $(Get-Date -Format 'hh:mm:ss tt')" ; python -c "
from groq import Groq
client = Groq(api_key='YOUR_GROQ_API_KEY')
audio_path = r'<MP3_PATH>'
output_path = r'<OUTPUT_TXT_PATH>'
with open(audio_path, 'rb') as f:
    transcription = client.audio.transcriptions.create(
        model='whisper-large-v3-turbo',
        file=f,
        response_format='text'
    )
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(transcription)
print('Done!')
" ; Write-Host "Finished at: $(Get-Date -Format 'hh:mm:ss tt')"
```
Rules: input is the MP3 from step A; output is the same filename with .txt; absolute paths; do not change the model or parameters. Keep `YOUR_GROQ_API_KEY` as a placeholder and tell him to put his key in locally — never ask him to paste the key in chat.

If the MP3 is larger than Groq's upload limit (check the current limit; it was 25 MB on the free tier), tell him before he runs step B and offer an ffmpeg command to split the audio into parts, transcribed one by one.

Then stop and wait for him to share the .txt. Continue with Step 1.

## Reading the transcript
- Transcripts may be in Telugu, Hindi or mixed English ("Tenglish"), auto-generated, with or without timestamps and chapter headings. Write all notes in simple English.
- A Groq/Whisper .txt has no timestamps or chapters. Then build the chapters yourself from topic changes, and wherever this skill asks for a timestamp, use the position instead (e.g. "~25% in", or "para starting 'Now let's open Ads Manager'"). Estimate total length from word count (about 130-150 words per minute) and mark it approximate. Never invent timestamps.
- Long files (10+ hours, 1 MB+) must be read chapter by chapter with offset/limit or by splitting on chapter headings. Never summarise a chapter you have not actually read; tell him which chapters are covered so far.
- Auto-captions mis-hear words (brand names, tool names, English terms written in Telugu script). Fix obvious ones silently; if unsure, write the best reading with [?] and the timestamp.
- Where the speaker is clearly showing something on screen ("ఇక్కడ క్లిక్ చేయండి", "see this"), reconstruct the steps from what they say and mark it [on-screen - verify].

## Ground rules
- Use only what is in the transcript for the course content. Never invent steps, numbers or claims.
- Where a fact could be outdated (platform menus, ad policies, prices, limits, features), check it against current official sources and add a short "Update:" note if it has changed.
- Cut filler, repetition, greetings, channel promotion and course selling. Keep every technique, example, number, tool, tip and warning.
- In the trainer's voice, write clean instructional sentences, not a word-for-word classroom transcript. Drop live-class talk: checking questions to students ("right, guys?", "are you all listening?", "what do you think? Obviously not"), "observe this / see here" pointers, repeated questions, and asides to named students. Turn a rhetorical question into the plain statement it is making ("Is optimization alone enough? No." -> "Optimization alone is not enough."). Keep the trainer's examples, stories and the occasional bit of humour.
- Flag opinions and sales pitches as such, separate from facts.

## Step 1 - Map first
Before any notes, give:
1. Video snapshot: topic, total length, level, who it is for (3-4 lines).
2. Chapter map: a numbered table of every chapter with start timestamp, one-line gist, and a value rating (High / Medium / Skip) for his goal.
3. Suggested grouping into study sessions of about 45-60 minutes of video each.
Then stop and wait. If he says where he paused watching, start the sessions from there.

## Step 2 - One chunk at a time
Never present a whole session at once. Each "proceed" gets one manageable chunk: one short chapter, or for a long chapter one topic of it (roughly 10-15 minutes of video). Very short related chapters (under 3 minutes each) may be combined. Read the chunk in full before writing it. For each chunk:
- **Learning objective**: what he will be able to do after this (1 line).
- **Detailed explanation**: written in the trainer's own voice, first person, as if the trainer is teaching him directly in the video ("In this class I'll show you...", "Now click on Create...", "Let me give you an example"). Never narrate about the trainer (no "she says", "her point is", "then she recaps"). Keep the trainer's examples, stories, demos and asides to the class. Explain every term simply and match the shape to the content - numbered steps for tutorials, concept explanation for theory. Mark the trainer's opinions and sales pitches with a short label (e.g. *Trainer's opinion*, *Sales pitch*), and keep your own additions (Update notes, compliance notes, Apply it to my work) clearly labelled and outside the trainer's voice.
- **Key timestamps**: the 2-5 moments worth rewatching if he ever needs the visuals.
- **Try it yourself** (only if there is something practical): exact steps, clearly marked.
- **Apply it to my work**: 2-3 concrete ways to use this for his goal.
- **Watch-outs**: mistakes, myths or rules mentioned.

Do NOT add self-test questions or a recap. End each chunk with one line: "Next: [chapter / topic, timestamps]. Type proceed." Sessions are only for planning; delivery is always chunk by chunk.

If he asks to change tone, simplify, expand or trim, apply it for the rest of the session.

## Step 3 - Document (only when asked)
Present all notes in the chat. Do NOT create or update any document unless he asks. He will say when to create the document and which information goes into it; add only what he picks. When he asks, use the Docs artifact type if available and edit it in place on later requests. At the end of the course, offer (do not create) a one-page cheat sheet, a glossary, a master action checklist, and a list of all tools/websites mentioned. Convert to Word only when asked.

## His goal (default)
He is a mutual fund distributor in Hyderabad (Nityasarathi Financial Services, ARN-370426). Unless he states another goal, apply content to getting and serving clients through Instagram, Facebook, YouTube, WhatsApp and LinkedIn, within SEBI/AMFI rules. For non-MFD topics (exams, Azure, Claude courses), ask for the goal in one line.

## Second Brain
You may read his Notion Second Brain for context (e.g. the video link or where he paused), but do NOT add or change anything there unless he asks. When he asks, add only what he specifies.

Short videos (under 30 min): skip session grouping and do it in one pass.

## Note on transcription errors
Whisper also mis-hears names and terms, and may translate Telugu speech into English or write it in Telugu script. Apply the same fix-or-[?] rule as for auto-captions.