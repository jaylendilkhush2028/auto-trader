"""Backlog idea #39121 (intraday_vol_breakout, 30m bars). Generated from research/backlog.jsonl.

Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. SPY on 5m bars, settings {'k': 0.3} | slight adjustment: market SPY -> SMH; 5m -> 30m bars.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39121
    rule = 'vol_breakout'
    symbols = ['SMH']
    timeframe = '30m'
    flat_overnight = True
    params = {'k': 0.3}
    description = "Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. SPY on 5m bars, settings {'k': 0.3} | slight adjustment: market SPY -> SMH; 5m -> 30m bars."
    source = "Williams, 'Long-Term Secrets to Short-Term Trading' (1999); Crabel, 'Day Trading with Short Term Price Patterns and Opening Range Breakout' (1990) https://www.luxalgo.com/library/concept/volatility-breakout/"
