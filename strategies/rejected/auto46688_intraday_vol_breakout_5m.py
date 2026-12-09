"""Backlog idea #46688 (intraday_vol_breakout, 5m bars). Generated from research/backlog.jsonl.

Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. SPY on 15m bars, settings {'k': 0.7} | variation: k 0.56 -> 0.28; 1m -> 5m bars; k 0.28 -> 0.35.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 46688
    rule = 'vol_breakout'
    symbols = ['TQQQ']
    timeframe = '5m'
    flat_overnight = True
    params = {'k': 0.35}
    description = "Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. SPY on 15m bars, settings {'k': 0.7} | variation: k 0.56 -> 0.28; 1m -> 5m bars; k 0.28 -> 0.35."
    source = "Williams, 'Long-Term Secrets to Short-Term Trading' (1999); Crabel, 'Day Trading with Short Term Price Patterns and Opening Range Breakout' (1990) https://www.luxalgo.com/library/concept/volatility-breakout/"
