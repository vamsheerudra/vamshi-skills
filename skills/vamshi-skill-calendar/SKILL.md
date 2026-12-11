---
name: "vamshi-skill-calendar"
description: "Use when Vamshi wants his Google Calendar meetings reviewed: next 7 days, join/skip calls, duplicates, clashes with work slots, pending RSVPs, then clean-up on his approval."
---

# Calendar meeting triage

Goal: Vamshi never has to scan his calendar himself. Claude pulls the week, makes a join/skip call on every meeting, and cleans up only what he approves.

## 1. Pull the week
- Google Calendar connector, primary calendar (vamsheerudra@gmail.com), list events ordered by start time, next 7 days (or the range he names).
- If the connector is not available, say so in one line and stop.

## 2. Spot problems
- **Duplicates**: same or near-same title with overlapping time (often one copy he created plus one from the Zoom/organizer invite). Keep the copy that has the organizer invite / join link; mark the other for removal.
- **Clashes with work slots**: Mon-Fri 10 AM-2 PM and 4-6 PM IST. A meeting inside a slot replaces that slot's planned work, so say so.
- **Pending RSVPs**: responseStatus = needsAction.
- **Heavy blocks**: anything 3+ hours, or the same event on 3+ days. Total the hours.

## 3. Make a call on each meeting
Judge against his two priorities: (1) the MFD practice (Nityasarathi): getting clients, compliance, products he sells; (2) active income (tech roles: Azure admin / DevOps).

- **Join**: directly moves a priority, e.g. client acquisition, marketing for MFDs, partner-platform training he uses, prospect/client meetings, interviews.
- **Sample**: unclear value or long (3+ hrs): attend the first 30-45 min, then decide.
- **Optional**: recurring community/mastermind calls; keep only if the last one gave him a concrete action.
- **Skip**: generic motivation or "financial freedom" funnels aimed at retail investors, upsell webinars, anything late-night that repeats content he already has.
- When unsure, say Sample rather than guess.
- His own past calls override these rules: if he skipped a similar meeting before, lean Skip and mention it.

## 4. Show it
One short table: When | Meeting | Call | Why (one line). Then:
- Duplicates and pending RSVPs as two short bullet lines.
- One first action only (the next decision he must make, with a time), ADHD-friendly.
- End with one approval question naming each action and its target in plain words.

## 5. Act only after he approves
- Decline/accept: respond to the event.
- Skip one occurrence of a recurring event he created: delete that instance only (no notifications). Never delete a whole series unless he says so.
- Remove duplicates: delete the extra copy, no notifications.
- Before acting, re-list events: he may already have changed things himself. Report what was already done vs what Claude did.
- Finish with the cleaned-up list of what's left.

## Rules
- Never accept, decline or delete without his approval in this run (a scheduled run only reports and asks).
- Times in IST, 12-hour format.
- Keep it concise.
