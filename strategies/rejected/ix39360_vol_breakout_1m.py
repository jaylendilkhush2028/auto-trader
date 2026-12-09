"""Backlog idea #39360 (intraday_vol_breakout, 1m bars). Generated from research/backlog.jsonl.

Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. TQQQ on 30m bars, settings as published | slight adjustment: market TQQQ -> QQQ; 30m -> 1m bars.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39360
    rule = 'vol_breakout'
    symbols = ['QQQ']
    timeframe = '1m'
    flat_overnight = True
    params = {}
    description = "Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. TQQQ on 30m bars, settings as published | slight adjustment: market TQQQ -> QQQ; 30m -> 1m bars."
    source = "Williams, 'Long-Term Secrets to Short-Term Trading' (1999); Crabel, 'Day Trading with Short Term Price Patterns and Opening Range Breakout' (1990) https://www.luxalgo.com/library/concept/volatility-breakout/"
