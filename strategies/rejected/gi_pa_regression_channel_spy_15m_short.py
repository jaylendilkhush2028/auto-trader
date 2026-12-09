"""Backlog idea #13388 (intraday_pa_regression_channel, 15m bars). Generated from research/backlog.jsonl.

[35 Linear regression channel] Buy a close below the lower 2-sd channel of a rising regression line, exit at the line (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13388
    rule = 'pa_regression_channel'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[35 Linear regression channel] Buy a close below the lower 2-sd channel of a rising regression line, exit at the line (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "Raff regression channel; Kaufman, 'Trading Systems and Methods' (6th ed.)"
