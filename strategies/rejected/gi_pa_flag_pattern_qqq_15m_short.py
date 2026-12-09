"""Backlog idea #16442 (intraday_pa_flag_pattern, 15m bars). Generated from research/backlog.jsonl.

Flags and pennants: a pole (a rise of at least `pole` ATR in at most 10 bars) followed by 3-max_len bars (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: chart patterns mark where many traders place orders and stops, so breaks of those levels can run.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16442
    rule = 'pa_flag_pattern'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "Flags and pennants: a pole (a rise of at least `pole` ATR in at most 10 bars) followed by 3-max_len bars (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = 'see docstring'
