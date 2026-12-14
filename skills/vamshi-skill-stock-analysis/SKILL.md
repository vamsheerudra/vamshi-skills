---
name: vamshi-skill-stock-analysis
description: Use when Vamshi asks to analyse an Indian (NSE/BSE) stock for his own investing or positional trading - fundamentals plus technicals, scores out of 10, a Buy/Accumulate/Hold/Avoid rating, and entry, stop-loss and targets.
---

# Indian stock analysis (fundamentals + technicals)

For Vamshi's **own** investing only. He is an AMFI-registered MFD (ARN-370426), not a SEBI Research Analyst or Investment Adviser. Never word the report for clients, never draft client messages recommending a stock, and if he asks for that, remind him in one line that stock recommendations to others need SEBI RA/IA registration.

Built from the best public skills (tradermonty us-stock-analysis, ajeeshworkspace india-stock-analysis, vishalmdi india-equity-report), adapted to India, his Kite connection and his rules.

## Inputs

- Stock name or NSE symbol (required). If it is ambiguous, search Kite and ask him to pick.
- Horizon: default **both** (long-term view and positional view). If he says only one, do only that.
- Capital for position sizing: optional. If given, pass it to the script; risk per trade defaults to 2%.

## Step 1: Resolve the stock (Kite)

`mcp__Zerodha_Kite__market` with `mode=search`, `search_mode=get_by_id`, `id=NSE:<SYMBOL>` (fall back to `search_mode=search` with the name). Note the `instrument_token`. Nifty 50's token is **256265**. If Kite errors because the session expired, tell him to reconnect Kite and continue with web data for prices, marking technicals as limited.

## Step 2: Fundamentals (web)

1. WebFetch `https://www.screener.in/company/<SYMBOL>/consolidated/` (use `/company/<SYMBOL>/` for standalone-only companies). Ask the fetch for: market cap, price, P/E, industry P/E, book value, ROCE, ROE, dividend yield, debt, 5y/3y sales and profit CAGR, 5y median P/E if shown, last 4-8 quarters of sales and profit, annual cash flow from operations vs net profit, promoter/FII/DII holding trend for the last 4+ quarters, pledge, and the pros/cons list.
2. For banks/NBFCs also get GNPA, NNPA, NIM, CASA, capital adequacy (latest results or investor presentation).
3. WebSearch for the last 90 days of news on the company: results, guidance, orders, management changes, regulatory action, block deals. Use 2-3 searches. Check the date and year of every item.
4. Score with `references/fundamentals.md`. Read it before scoring. Apply the hard red-flag cap.

Rules: figures in ₹ crore; Indian FY runs April-March (FY26 = Apr 2025-Mar 2026); prefer consolidated numbers; Screener's pros/cons are machine-made, so use them as prompts, not conclusions. If a number is missing, say "not found" and score that block at half or less. Never invent figures.

## Step 3: Technicals (Kite + script)

1. `mode=historical`, `interval=day`, the stock's token, from about **400 calendar days ago** to the last completed session. Do the same for Nifty 50 (256265). If the market is open now (9:15 AM-3:30 PM IST on a trading day), drop today's partial candle.
2. Write both to CSV files in the workspace (`date,open,high,low,close,volume`, date as YYYY-MM-DD). Keep only those columns to keep it short.
3. Run the script that ships in this skill's folder (`<skill base directory>/scripts/ta.py`; it needs only Python 3): `python3 <skill dir>/scripts/ta.py stock.csv --bench nifty.csv [--capital <INR> --risk 2]`. If no shell is available, compute the trend checks, RSI and 52-week position from the candles carefully and say the score is approximate.
4. Read the JSON with `references/technicals.md`. The script's `technical_score` is the technical score. Don't re-score it by hand. You may add one line if something it can't see matters (a gap-down on results, an index exclusion).

If there are fewer than about 260 candles (a recent IPO), say which indicators are missing.

## Step 4: Verdict

Weights: **long-term view** = 70% fundamental + 30% technical; **positional view** = 60% technical + 40% fundamental.

| Long-term | Rule |
|---|---|
| Buy | F ≥ 7 and T ≥ 5 |
| Accumulate on dips | F ≥ 7 and T < 5 (good business, weak chart: stagger buys, near support) |
| Hold / Watchlist | F 5-6.9 |
| Avoid | F < 5, or any hard red flag |

| Positional | Rule |
|---|---|
| Buy (positional) | T ≥ 7 and F ≥ 5, stop within 10%, and reward/risk to the first resistance ≥ 2 |
| Wait for trigger | T 5-6.9, or a good stock far from its buy zone: give the exact trigger (close above X on volume) |
| Avoid | T < 5, or F < 5 |

Levels: take entry, stop, targets and quantity from the script's `trade_plan_draft`, then apply the entry rules in `references/technicals.md` (buy zone vs breakout trigger, don't chase). Round prices to ₹0.05 ticks only where it reads naturally; otherwise whole rupees are fine.

## Step 5: Report (chat, concise, tables)

1. **Snapshot**: name, symbol, sector, price and date, market cap, one line on what the company does.
2. **Verdict box**: Long-term: rating (F x/10, T y/10). Positional: rating. One line on why.
3. **Fundamentals table**: metric | value | read (good/ok/weak) for growth, ROCE/ROE (or ROA/GNPA for lenders), D/E, CFO/PAT, P/E vs 5y median and industry, PEG, promoter holding/pledge, FII/DII trend. Then fundamental score with a one-line reason per block.
4. **Technicals table**: trend (price vs 20/50/200-DMA, trend template x/7), RSI, MACD, ADX, relative strength vs Nifty 3m/6m, volume, 52-week position, support and resistance. Then the technical score and breakdown.
5. **Trade plan** (if positional view is Buy or Wait): buy zone or trigger, stop-loss and basis, T1 (nearest resistance), T2/T3 (2R/3R), risk %, quantity for his capital if given, and when to trail the stop.
6. **Bull case / bear case**: 2-3 points each, from the data.
7. **What would change the view**: 2-3 specific triggers (e.g. "close below 200-DMA ₹X", "pledge rises", "next quarter sales growth below 10%").
8. **Sources and data time**: Screener page, Kite candles up to <date>, news links.
9. Disclaimer line: "For my own decision-making; not investment advice. Markets carry risk."

Keep it scannable: tables over prose, no padding. Apply his ADHD-style preference: end with **one** first action (e.g. "Set a price alert at ₹X on Kite").

## Optional follow-ups (only when he asks)

- **Compare** 2-3 stocks: run steps 2-3 for each, one side-by-side table of scores and key metrics.
- **Alert**: he may ask to set a Kite price alert at the buy trigger or stop. Use the Kite `alerts` tool only after he confirms the exact level. Never place orders.
- **Save**: ask whether to save the analysis to his Notion Second Brain (Notes, Type = Reference), and write only if he says yes.
