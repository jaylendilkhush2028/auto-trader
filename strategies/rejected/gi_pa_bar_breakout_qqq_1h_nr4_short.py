"""Backlog idea #16459 (intraday_pa_bar_breakout, 1h bars). Generated from research/backlog.jsonl.

Bar-pattern breakouts and their failures. (intraday bars, flat at the close) QQQ on 1h bars, settings {'kind': 'nr4', 'short': True}.
Why it might work: chart patterns mark where many traders place orders and stops, so breaks of those levels can run.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16459
    rule = 'pa_bar_breakout'
    symbols = ['QQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {'kind': 'nr4', 'short': True}
    description = "Bar-pattern breakouts and their failures. (intraday bars, flat at the close) QQQ on 1h bars, settings {'kind': 'nr4', 'short': True}."
    source = 'see docstring'
