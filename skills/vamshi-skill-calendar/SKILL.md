---
name: "vamshi-skill-calendar"
description: "Use when Vamshi wants his meetings reviewed from Google Calendar, Gmail and WhatsApp: next 7 days, join/skip calls, missing invites, duplicates, clashes, pending RSVPs, then clean-up on his approval."
---

# Calendar meeting triage

Goal: Vamshi never has to scan his calendar, inbox or WhatsApp himself. Claude pulls the week from all three, makes a join/skip call on every meeting, and changes the calendar only with his approval.

## 0. Read standing decisions first
- Read his Notion Second Brain note "Decision: calendar meeting triage (skill + weekday task)" for standing calls (sessions he wants or skips, series he keeps). These override the default rules in section 3.

## 1. Pull the week
- **Calendar**: Google Calendar connector, primary calendar (vamsheerudra@gmail.com), list events ordered by start time, next 7 days (or the range he names). If the connector is not available, say so in one line and stop.
- **Gmail**: search the last 14 days for Zoom confirmations/reminders, Google Calendar invitations, Meet/Teams links and registration confirmations; read the relevant threads in full for exact dates and times. If Gmail is not connected, say so in one line and continue.
- **WhatsApp**: only through his Chrome (Claude in Chrome) at web.whatsapp.com, which is already linked. Search for "zoom.us", "meet.google" and "webinar" and read the search results only; never open chats (keeps them unread) and never send anything. Close the tab after. If Chrome isn't available or WhatsApp shows a QR code, say "WhatsApp not checked" in one line and continue.
- Merge all three. Mark each meeting "on calendar" or "missing from calendar" and note its source.

## 2. Spot problems
- **Duplicates**: same or near-same title with overlapping time (often one copy he created plus one from the Zoom/organizer invite). Keep the copy that has the organizer invite / join link; mark the other for removal.
- **Clashes with work slots**: Mon-Fri 10 AM-2 PM and 4-6 PM IST. A meeting inside a slot replaces that slot's planned work, so say so.
- **Pending RSVPs**: responseStatus = needsAction.
- **Heavy blocks**: anything 3+ hours, or the same event on 3+ days. Total the hours.
- **Missing invites**: meetings found in Gmail or WhatsApp but not on the calendar.
- **Day labels**: for multi-day programs, check the day numbers on the calendar against the organiser's messages (e.g. "Day 2 starts today") and flag any mismatch.

## 3. Make a call on each meeting
Judge against his two priorities: (1) the MFD practice (Nityasarathi): getting clients, compliance, products he sells; (2) active income (tech roles: Azure admin / DevOps).

- **Join**: directly moves a priority, e.g. client acquisition, marketing for MFDs, partner-platform training he uses, prospect/client meetings, interviews.
- **Sample**: unclear value or long (3+ hrs): attend the first 30-45 min, then decide.
- **Optional**: recurring community/mastermind calls; keep only if the last one gave him a concrete action.
- **Skip**: generic motivation or "financial freedom" funnels aimed at retail investors, upsell webinars, anything late-night that repeats content he already has.
- When unsure, say Sample rather than guess.
- Before calling a webinar, read its pitch in the email or WhatsApp messages; promises like guaranteed or "auto-pilot" returns and "revealed live only" mark a sales funnel.
- **Multi-session series** (e.g. a 12-session certification): ask which sessions he wants, map session numbers to dates from the confirmation email (say when a date is worked out from order), and track only those. Record the choice in the Notion note.
- His own past calls override these rules: if he skipped a similar meeting before, lean Skip and mention it.

## 4. Show it
One short table: When | Meeting | Source | Call | Why (one line). Then:
- Duplicates, pending RSVPs and missing-from-calendar items as short bullet lines.
- One first action only (the next decision he must make, with a time), ADHD-friendly.
- End with one approval question naming each action and its target in plain words.

## 5. Act only after he approves
- Decline/accept: respond to the event.
- Skip one occurrence of a recurring event he created: delete that instance only (no notifications). Never delete a whole series unless he says so.
- Remove duplicates: delete the extra copy, no notifications.
- Add a missing invite: create the event with the join link and any webinar ID/passcode in it, no notifications. If the source gives no end time, use a 1-hour block and say so in the event description.
- Restore a deleted occurrence: create it again as a single event with the same link (a deleted instance can't be undone).
- Never register for a webinar or reply to an organiser on his behalf; tell him where the registration link is.
- Before acting, re-list events: he may already have changed things himself. Report what was already done vs what Claude did.
- Finish with the cleaned-up list of what's left.
- Record new standing decisions (sessions wanted, series kept, items skipped) in the Notion note from section 0.

## Rules
- Never accept, decline, add or delete without his approval in this run (a scheduled run only reports and asks).
- Times in IST, 12-hour format.
- Keep it concise.
