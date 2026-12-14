# Technical scoring and reading guide

`scripts/ta.py` computes the score so it is the same every time. This file explains the points and how to read them.

## Technical score (0-10)

| Block | Points | Rule |
|---|---|---|
| Trend | 4 | +1 each: price > 200-DMA; 200-DMA rising over 20 sessions; 50-DMA > 200-DMA; price > 50-DMA |
| Momentum | 2 | RSI(14) 50-70 → +1.5; 40-50 or 70-80 → +0.75; MACD histogram > 0 → +0.5 |
| Relative strength | 2 | +1 if it beat Nifty 50 over 6 months; +1 over 3 months (falls back to plain 6m/3m returns if Nifty data is missing; say so) |
| Volume | 1 | +1 if volume on up days beat volume on down days over the last 50 sessions (accumulation) |
| Position | 1 | within 15% of the 52-week high → +1; 15-30% below → +0.5 |

Score bands: 8-10 strong uptrend; 6-7.5 constructive; 4-5.5 mixed or basing; below 4 downtrend.

## Reading the rest of the output

- **Trend template** (Minervini, 7 checks): 7/7 is a textbook Stage 2 uptrend. 5-6 means the trend is forming. Below 4 means it isn't a positional candidate yet, however good the business.
- **ADX(14)**: above 25 means a strong trend. Below 20 means sideways, so breakouts often fail. +DI above −DI means buyers are in control.
- **RSI above 70** in a strong uptrend is normal; don't call it "overbought, sell" on that alone. Say it is stretched and better to buy on pullbacks.
- **Bollinger %B above 1** means price closed above the upper band, which is stretched short term.
- **ATR %** is the typical daily move. Stops tighter than about 1 ATR get hit by noise.
- **Volume**: last session above 1.5× the 20-day average on an up day shows conviction. On a down day it shows distribution.
- **Support/resistance**: swing levels from the last ~150 sessions. More touches make a level stronger. Classic pivots are for the next session only.
- **Golden/death cross date**: a recent golden cross (under 2 months) with a rising 200-DMA is constructive. Crosses lag, so never use one alone.

## Trade plan rules (positional)

- **Entry**:
  - In an uptrend, buy near support or the 20/50-DMA on a pullback ("buy zone" = the nearest support up to the current price, if within about 1 ATR).
  - In a base, wait for a close above resistance on volume above 1.5× average ("breakout trigger").
  - Do not chase a stock more than about 2 ATR above its 20-DMA.
- **Stop-loss**: the script's stop (below the first support at least 1 ATR away, or 2.5× ATR). If the stop is more than 10% away, say the setup is too wide for positional trading and suggest waiting.
- **Targets**: the nearest resistance first, then 2R and 3R (R = entry − stop). If the nearest resistance is below 2R, the reward/risk is poor. Say so.
- **Position size**: risk ≤2% of capital per trade (Vamshi's rule). Size = (capital × 2%) ÷ (entry − stop). Also cap one position at 20% of capital even if the formula allows more.
- **Review**: trail the stop to below the 20-DMA or the latest higher low once the price reaches 1R.
