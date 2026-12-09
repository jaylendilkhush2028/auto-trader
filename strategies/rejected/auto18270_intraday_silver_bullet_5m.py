"""Backlog idea #18270 (intraday_silver_bullet, 5m bars). Generated from research/backlog.jsonl.

ICT Silver Bullet: first fair value gap in the 10:00-11:00 window after a liquidity sweep of the opening range (or yesterday's low/high), stop behind the gap's first candle, 2R target, flat at the close. SPY on 5m bars, settings {'rr': 1.5} | variation: rr 1.5 -> 2.25; SPY -> DIA.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 18270
    rule = 'silver_bullet'
    symbols = ['DIA']
    timeframe = '5m'
    flat_overnight = True
    params = {'rr': 2.25}
    description = "ICT Silver Bullet: first fair value gap in the 10:00-11:00 window after a liquidity sweep of the opening range (or yesterday's low/high), stop behind the gap's first candle, 2R target, flat at the close. SPY on 5m bars, settings {'rr': 1.5} | variation: rr 1.5 -> 2.25; SPY -> DIA."
    source = "ICT Silver Bullet (Huddleston); rules as tested in Trader's Second Brain 'first FVG after 10am' (MNQ, 3 years: 1,566 trades, PF 1.16) https://traderssecondbrain.com/strategies/ict-silver-bullet-first-fvg-after-10am"
