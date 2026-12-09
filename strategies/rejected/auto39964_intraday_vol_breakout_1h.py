"""Backlog idea #39964 (intraday_vol_breakout, 1h bars). Generated from research/backlog.jsonl.

Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. QQQ on 30m bars, settings {'k': 0.3} | variation: 1h -> 30m bars; 30m -> 1h bars; k 0.36 -> 0.45.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39964
    rule = 'vol_breakout'
    symbols = ['TQQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {'k': 0.45}
    description = "Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. QQQ on 30m bars, settings {'k': 0.3} | variation: 1h -> 30m bars; 30m -> 1h bars; k 0.36 -> 0.45."
    source = "Williams, 'Long-Term Secrets to Short-Term Trading' (1999); Crabel, 'Day Trading with Short Term Price Patterns and Opening Range Breakout' (1990) https://www.luxalgo.com/library/concept/volatility-breakout/"
