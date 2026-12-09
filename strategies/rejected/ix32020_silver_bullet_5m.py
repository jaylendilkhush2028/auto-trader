"""Backlog idea #32020 (intraday_silver_bullet, 5m bars). Generated from research/backlog.jsonl.

ICT Silver Bullet: first fair value gap in the 10:00-11:00 window after a liquidity sweep of the opening range (or yesterday's low/high), stop behind the gap's first candle, 2R target, flat at the close. IWM on 5m bars, settings as published | slight adjustment: market IWM -> XLF.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 32020
    rule = 'silver_bullet'
    symbols = ['XLF']
    timeframe = '5m'
    flat_overnight = True
    params = {}
    description = "ICT Silver Bullet: first fair value gap in the 10:00-11:00 window after a liquidity sweep of the opening range (or yesterday's low/high), stop behind the gap's first candle, 2R target, flat at the close. IWM on 5m bars, settings as published | slight adjustment: market IWM -> XLF."
    source = "ICT Silver Bullet (Huddleston); rules as tested in Trader's Second Brain 'first FVG after 10am' (MNQ, 3 years: 1,566 trades, PF 1.16) https://traderssecondbrain.com/strategies/ict-silver-bullet-first-fvg-after-10am"
