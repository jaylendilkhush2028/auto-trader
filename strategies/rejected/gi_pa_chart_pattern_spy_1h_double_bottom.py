"""Backlog idea #16429 (intraday_pa_chart_pattern, 1h bars). Generated from research/backlog.jsonl.

Classic chart patterns from confirmed swing points (Lo, Mamaysky & Wang 2000 definitions; Bulkowski, (intraday bars, flat at the close) SPY on 1h bars, settings {'pattern': 'double_bottom'}.
Why it might work: chart patterns mark where many traders place orders and stops, so breaks of those levels can run.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16429
    rule = 'pa_chart_pattern'
    symbols = ['SPY']
    timeframe = '1h'
    flat_overnight = True
    params = {'pattern': 'double_bottom'}
    description = "Classic chart patterns from confirmed swing points (Lo, Mamaysky & Wang 2000 definitions; Bulkowski, (intraday bars, flat at the close) SPY on 1h bars, settings {'pattern': 'double_bottom'}."
    source = 'see docstring'
