"""Backlog idea #17266 (intraday_vol_breakout, 30m bars). Generated from research/backlog.jsonl.

Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. QQQ on 30m bars, settings {'k': 0.7} | variation: k 0.7 -> 0.49; k 0.49 -> 0.6125; k 0.6125 -> 0.9188.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17266
    rule = 'vol_breakout'
    symbols = ['QQQ']
    timeframe = '30m'
    flat_overnight = True
    params = {'k': 0.9188}
    description = "Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. QQQ on 30m bars, settings {'k': 0.7} | variation: k 0.7 -> 0.49; k 0.49 -> 0.6125; k 0.6125 -> 0.9188."
    source = "Williams, 'Long-Term Secrets to Short-Term Trading' (1999); Crabel, 'Day Trading with Short Term Price Patterns and Opening Range Breakout' (1990) https://www.luxalgo.com/library/concept/volatility-breakout/"
