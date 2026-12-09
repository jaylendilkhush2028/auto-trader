"""Backlog idea #40122 (intraday_vol_breakout, 30m bars). Generated from research/backlog.jsonl.

Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. QQQ on 30m bars, settings {'k': 0.3} | variation: k 0.6 -> 1.2; k 1.2 -> 0.96; k 0.96 -> 0.48.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 40122
    rule = 'vol_breakout'
    symbols = ['TQQQ']
    timeframe = '30m'
    flat_overnight = True
    params = {'k': 0.48}
    description = "Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. QQQ on 30m bars, settings {'k': 0.3} | variation: k 0.6 -> 1.2; k 1.2 -> 0.96; k 0.96 -> 0.48."
    source = "Williams, 'Long-Term Secrets to Short-Term Trading' (1999); Crabel, 'Day Trading with Short Term Price Patterns and Opening Range Breakout' (1990) https://www.luxalgo.com/library/concept/volatility-breakout/"
