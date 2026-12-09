"""Backlog idea #46012 (intraday_vol_breakout, 1h bars). Generated from research/backlog.jsonl.

Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. QQQ on 30m bars, settings {'k': 0.3} | variation: k 0.384 -> 0.2688; k 0.2688 -> 0.336; 30m -> 1h bars.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 46012
    rule = 'vol_breakout'
    symbols = ['TQQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {'k': 0.336}
    description = "Larry Williams volatility breakout: buy above today's open + k x yesterday's range (sell below open - k x range), stop at the open, flat at the close. QQQ on 30m bars, settings {'k': 0.3} | variation: k 0.384 -> 0.2688; k 0.2688 -> 0.336; 30m -> 1h bars."
    source = "Williams, 'Long-Term Secrets to Short-Term Trading' (1999); Crabel, 'Day Trading with Short Term Price Patterns and Opening Range Breakout' (1990) https://www.luxalgo.com/library/concept/volatility-breakout/"
