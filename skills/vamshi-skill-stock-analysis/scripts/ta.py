#!/usr/bin/env python3
"""Technical indicators and a 0-10 technical score for one NSE stock.

Pure Python, no third-party packages.

Input CSV (header required, oldest row first or any order):
    date,open,high,low,close,volume
Dates as YYYY-MM-DD. Use completed daily candles only (drop today's row
if the market is still open). Give at least 260 rows for full results.

Usage:
    python3 ta.py stock.csv [--bench nifty.csv] [--capital 100000 --risk 2]

Prints one JSON object. Fields that need more history than given are null.
"""
import csv, json, math, sys, argparse


def load(path):
    rows = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            k = {x.strip().lower(): v for x, v in r.items() if x}
            try:
                rows.append({
                    "date": k["date"].strip()[:10],
                    "open": float(k.get("open") or k["close"]),
                    "high": float(k["high"]),
                    "low": float(k["low"]),
                    "close": float(k["close"]),
                    "volume": float(k.get("volume") or 0),
                })
            except (KeyError, ValueError):
                continue
    rows.sort(key=lambda r: r["date"])
    out = []
    for r in rows:  # drop duplicate dates, keep last
        if out and out[-1]["date"] == r["date"]:
            out[-1] = r
        else:
            out.append(r)
    return out


def sma(xs, n):
    out = [None] * len(xs)
    s = 0.0
    for i, x in enumerate(xs):
        s += x
        if i >= n:
            s -= xs[i - n]
        if i >= n - 1:
            out[i] = s / n
    return out


def ema(xs, n):
    out = [None] * len(xs)
    if len(xs) < n:
        return out
    k = 2 / (n + 1)
    e = sum(xs[:n]) / n
    out[n - 1] = e
    for i in range(n, len(xs)):
        e = xs[i] * k + e * (1 - k)
        out[i] = e
    return out


def wilder(xs, n):
    """Wilder smoothing (RMA) seeded with the simple mean of the first n values."""
    out = [None] * len(xs)
    if len(xs) < n:
        return out
    a = sum(xs[:n]) / n
    out[n - 1] = a
    for i in range(n, len(xs)):
        a = (a * (n - 1) + xs[i]) / n
        out[i] = a
    return out


def rsi(close, n=14):
    out = [None] * len(close)
    if len(close) <= n:
        return out
    gains = [max(close[i] - close[i - 1], 0) for i in range(1, len(close))]
    losses = [max(close[i - 1] - close[i], 0) for i in range(1, len(close))]
    ag, al = wilder(gains, n), wilder(losses, n)
    for i in range(len(gains)):
        if ag[i] is None:
            continue
        if al[i] == 0:
            out[i + 1] = 100.0 if ag[i] > 0 else 50.0
        else:
            rs = ag[i] / al[i]
            out[i + 1] = 100 - 100 / (1 + rs)
    return out


def true_range(h, l, c):
    tr = [h[0] - l[0]]
    for i in range(1, len(c)):
        tr.append(max(h[i] - l[i], abs(h[i] - c[i - 1]), abs(l[i] - c[i - 1])))
    return tr


def adx(h, l, c, n=14):
    size = len(c)
    pdm, ndm = [0.0], [0.0]
    for i in range(1, size):
        up, dn = h[i] - h[i - 1], l[i - 1] - l[i]
        pdm.append(up if up > dn and up > 0 else 0.0)
        ndm.append(dn if dn > up and dn > 0 else 0.0)
    tr = true_range(h, l, c)
    atr_, sp, sn = wilder(tr[1:], n), wilder(pdm[1:], n), wilder(ndm[1:], n)
    pdi, ndi, dx = [None] * size, [None] * size, []
    for i in range(len(atr_)):
        if atr_[i] is None or atr_[i] == 0:
            dx.append(None)
            continue
        p, m = 100 * sp[i] / atr_[i], 100 * sn[i] / atr_[i]
        pdi[i + 1], ndi[i + 1] = p, m
        dx.append(0.0 if p + m == 0 else 100 * abs(p - m) / (p + m))
    vals = [d for d in dx if d is not None]
    adx_out = [None] * size
    if len(vals) >= n:
        sm = wilder(vals, n)
        offset = size - len(vals)
        for j, v in enumerate(sm):
            if v is not None:
                adx_out[j + offset] = v
    return adx_out, pdi, ndi


def last(xs):
    return xs[-1] if xs else None


def r2(x, d=2):
    return None if x is None else round(x, d)


def pct(a, b):
    return None if a is None or b in (None, 0) else (a / b - 1) * 100


def ret(close, days):
    return pct(close[-1], close[-1 - days]) if len(close) > days else None


def swing_levels(rows, lookback=150, win=5, tol=1.5):
    """Pivot highs/lows (win bars each side), clustered within tol %."""
    seg = rows[-lookback:]
    piv = []
    for i in range(win, len(seg) - win):
        hs = [r["high"] for r in seg[i - win:i + win + 1]]
        ls = [r["low"] for r in seg[i - win:i + win + 1]]
        if seg[i]["high"] == max(hs):
            piv.append(seg[i]["high"])
        if seg[i]["low"] == min(ls):
            piv.append(seg[i]["low"])
    piv.sort()
    clusters = []
    for p in piv:
        if clusters and (p / clusters[-1][-1] - 1) * 100 <= tol:
            clusters[-1].append(p)
        else:
            clusters.append([p])
    lv = [(sum(c) / len(c), len(c)) for c in clusters]
    price = rows[-1]["close"]
    sup = sorted([x for x in lv if x[0] < price], key=lambda x: -x[0])[:3]
    res = sorted([x for x in lv if x[0] > price], key=lambda x: x[0])[:3]
    return ([{"level": r2(a), "touches": t} for a, t in sup],
            [{"level": r2(a), "touches": t} for a, t in res])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--bench", help="Nifty 50 daily CSV for relative strength")
    ap.add_argument("--capital", type=float, help="capital in INR for position size")
    ap.add_argument("--risk", type=float, default=2.0, help="risk per trade, %% of capital")
    a = ap.parse_args()

    rows = load(a.csv)
    if len(rows) < 30:
        print(json.dumps({"error": "need at least 30 daily candles, got %d" % len(rows)}))
        return
    c = [r["close"] for r in rows]
    h = [r["high"] for r in rows]
    l = [r["low"] for r in rows]
    v = [r["volume"] for r in rows]
    price, n = c[-1], len(c)

    s20, s50, s150, s200 = sma(c, 20), sma(c, 50), sma(c, 150), sma(c, 200)
    e20 = ema(c, 20)
    r14 = rsi(c, 14)
    e12, e26 = ema(c, 12), ema(c, 26)
    macd = [None if x is None or y is None else x - y for x, y in zip(e12, e26)]
    mv = [m for m in macd if m is not None]
    sig_raw = ema(mv, 9)
    sig = [None] * (n - len(mv)) + sig_raw
    hist = [None if m is None or s is None else m - s for m, s in zip(macd, sig)]
    tr = true_range(h, l, c)
    atr = [None] + wilder(tr[1:], 14)
    adx14, pdi, ndi = adx(h, l, c, 14)
    sd20 = [None] * n
    for i in range(19, n):
        w = c[i - 19:i + 1]
        m = sum(w) / 20
        sd20[i] = math.sqrt(sum((x - m) ** 2 for x in w) / 20)
    bb_up = None if s20[-1] is None else s20[-1] + 2 * sd20[-1]
    bb_lo = None if s20[-1] is None else s20[-1] - 2 * sd20[-1]

    def slope(series, days=20):
        if len(series) <= days or series[-1] is None or series[-1 - days] is None:
            return None
        return pct(series[-1], series[-1 - days])

    # last 50/200 crossover
    cross = None
    for i in range(n - 1, 0, -1):
        if None in (s50[i], s200[i], s50[i - 1], s200[i - 1]):
            break
        if (s50[i] > s200[i]) != (s50[i - 1] > s200[i - 1]):
            cross = {"type": "golden" if s50[i] > s200[i] else "death", "date": rows[i]["date"]}
            break

    w52 = rows[-252:] if n >= 252 else rows
    hi52, lo52 = max(r["high"] for r in w52), min(r["low"] for r in w52)

    up_vol = sum(v[i] for i in range(max(1, n - 50), n) if c[i] > c[i - 1])
    dn_vol = sum(v[i] for i in range(max(1, n - 50), n) if c[i] < c[i - 1])
    obv = [0.0]
    for i in range(1, n):
        obv.append(obv[-1] + (v[i] if c[i] > c[i - 1] else -v[i] if c[i] < c[i - 1] else 0))
    v20, v50 = sma(v, 20), sma(v, 50)

    sup, res = swing_levels(rows)
    pr = rows[-1]
    pp = (pr["high"] + pr["low"] + pr["close"]) / 3
    pivots = {"P": r2(pp), "R1": r2(2 * pp - pr["low"]), "S1": r2(2 * pp - pr["high"]),
              "R2": r2(pp + pr["high"] - pr["low"]), "S2": r2(pp - pr["high"] + pr["low"])}

    # Minervini trend template
    tt = None
    if s200[-1] is not None and s150[-1] is not None and len(s200) > 21 and s200[-22] is not None:
        checks = {
            "price_above_150_and_200": price > s150[-1] and price > s200[-1],
            "sma150_above_sma200": s150[-1] > s200[-1],
            "sma200_rising_1m": s200[-1] > s200[-22],
            "sma50_above_150_and_200": s50[-1] > s150[-1] and s50[-1] > s200[-1],
            "price_above_sma50": price > s50[-1],
            "at_least_30pct_above_52w_low": price >= lo52 * 1.30,
            "within_25pct_of_52w_high": price >= hi52 * 0.75,
        }
        tt = {"passed": sum(checks.values()), "of": len(checks), "checks": checks}

    # relative strength vs benchmark
    rs = None
    if a.bench:
        b = {r["date"]: r["close"] for r in load(a.bench)}
        common = [r for r in rows if r["date"] in b]
        if len(common) > 130:
            def rel(days):
                s0, s1 = common[-1 - days]["close"], common[-1]["close"]
                b0, b1 = b[common[-1 - days]["date"]], b[common[-1]["date"]]
                return ((s1 / s0) / (b1 / b0) - 1) * 100
            rs = {"vs_nifty_3m_pct": r2(rel(63)), "vs_nifty_6m_pct": r2(rel(126)),
                  "vs_nifty_12m_pct": r2(rel(250)) if len(common) > 250 else None}

    # ---- technical score (0-10), rubric in references/technicals.md ----
    sc, why = 0.0, []
    def add(pts, cond, label):
        nonlocal sc
        if cond:
            sc += pts
            why.append("+%s %s" % (pts, label))
    if s200[-1] is not None:
        add(1, price > s200[-1], "price above 200-DMA")
        add(1, (slope(s200) or 0) > 0, "200-DMA rising")
        add(1, s50[-1] > s200[-1], "50-DMA above 200-DMA")
    if s50[-1] is not None:
        add(1, price > s50[-1], "price above 50-DMA")
    rv = r14[-1]
    if rv is not None:
        if 50 <= rv <= 70:
            add(1.5, True, "RSI in bullish zone 50-70")
        elif 40 <= rv < 50 or 70 < rv <= 80:
            add(0.75, True, "RSI neutral/stretched")
    add(0.5, hist[-1] is not None and hist[-1] > 0, "MACD histogram positive")
    if rs:
        add(1, (rs["vs_nifty_6m_pct"] or 0) > 0, "outperformed Nifty over 6m")
        add(1, (rs["vs_nifty_3m_pct"] or 0) > 0, "outperformed Nifty over 3m")
    else:
        r6, r3 = ret(c, 126), ret(c, 63)
        add(1, r6 is not None and r6 > 0, "6m return positive (no benchmark given)")
        add(1, r3 is not None and r3 > 0, "3m return positive (no benchmark given)")
    add(1, up_vol > dn_vol, "up-day volume beat down-day volume (50d)")
    d_hi = pct(price, hi52)
    if d_hi is not None:
        if d_hi >= -15:
            add(1, True, "within 15% of 52-week high")
        elif d_hi >= -30:
            add(0.5, True, "15-30% below 52-week high")
    score = round(min(sc, 10), 1)

    # ---- levels ----
    a14 = atr[-1]
    near_sup = sup[0]["level"] if sup else None
    near_res = res[0]["level"] if res else None
    stop, stop_basis = None, None
    if a14:
        # first support at least 1 ATR below price, so normal noise does not hit the stop
        base = next((s["level"] for s in sup if s["level"] <= price - a14), None)
        atr_stop = price - 2.5 * a14
        if base is not None and base - 0.5 * a14 >= atr_stop:
            stop, stop_basis = base - 0.5 * a14, "below swing support %s minus 0.5 ATR" % base
        else:
            stop, stop_basis = atr_stop, "2.5 x ATR below price"
    risk_ps = None if stop is None else price - stop
    targets = []
    if risk_ps:
        targets = [{"label": "2R", "price": r2(price + 2 * risk_ps)},
                   {"label": "3R", "price": r2(price + 3 * risk_ps)}]
    size = None
    if a.capital and risk_ps:
        qty_risk = int((a.capital * a.risk / 100) // risk_ps)
        qty_cap = int((a.capital * 0.20) // price)  # one position at most 20% of capital
        qty = min(qty_risk, qty_cap)
        size = {"capital": a.capital, "risk_pct": a.risk, "max_loss_inr": r2(qty * risk_ps),
                "capped_at_20pct": qty_cap < qty_risk,
                "qty": qty, "position_value_inr": r2(qty * price),
                "position_pct_of_capital": r2(qty * price / a.capital * 100)}

    out = {
        "as_of": pr["date"], "candles": n, "close": r2(price),
        "returns_pct": {"1m": r2(ret(c, 21)), "3m": r2(ret(c, 63)), "6m": r2(ret(c, 126)), "12m": r2(ret(c, 250))},
        "week52": {"high": r2(hi52), "low": r2(lo52), "pct_from_high": r2(d_hi), "pct_above_low": r2(pct(price, lo52))},
        "moving_averages": {"sma20": r2(s20[-1]), "ema20": r2(e20[-1]), "sma50": r2(s50[-1]),
                            "sma150": r2(s150[-1]), "sma200": r2(s200[-1]),
                            "sma50_slope_20d_pct": r2(slope(s50)), "sma200_slope_20d_pct": r2(slope(s200)),
                            "last_cross_50_200": cross},
        "momentum": {"rsi14": r2(rv), "macd": r2(macd[-1]), "macd_signal": r2(sig[-1]), "macd_hist": r2(hist[-1]),
                     "adx14": r2(adx14[-1]), "plus_di": r2(pdi[-1]), "minus_di": r2(ndi[-1])},
        "volatility": {"atr14": r2(a14), "atr_pct": r2(None if not a14 else a14 / price * 100),
                       "bb_upper": r2(bb_up), "bb_lower": r2(bb_lo),
                       "bb_pct_b": r2(None if bb_up is None or bb_up == bb_lo else (price - bb_lo) / (bb_up - bb_lo))},
        "volume": {"last": v[-1], "avg20": r2(v20[-1], 0), "avg50": r2(v50[-1], 0),
                   "last_vs_avg20": r2(None if not v20[-1] else v[-1] / v20[-1]),
                   "updown_volume_ratio_50d": r2(None if dn_vol == 0 else up_vol / dn_vol),
                   "obv_rising_20d": obv[-1] > obv[-21] if n > 21 else None},
        "levels": {"support": sup, "resistance": res, "classic_pivots_next_session": pivots},
        "trend_template": tt,
        "relative_strength": rs,
        "technical_score": score, "score_breakdown": why,
        "trade_plan_draft": {"entry_ref": r2(price), "stop": r2(stop), "stop_basis": stop_basis,
                             "risk_per_share": r2(risk_ps), "risk_pct": r2(None if not risk_ps else risk_ps / price * 100),
                             "nearest_resistance": near_res, "targets": targets, "position_size": size},
    }
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
