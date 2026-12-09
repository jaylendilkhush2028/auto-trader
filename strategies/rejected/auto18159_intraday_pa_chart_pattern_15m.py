"""Backlog idea #18159 (intraday_pa_chart_pattern, 15m bars). Generated from research/backlog.jsonl.

Classic chart patterns from confirmed swing points (Lo, Mamaysky & Wang 2000 definitions; Bulkowski, (intraday bars, flat at the close) QQQ on 15m bars, settings {'pattern': 'asc_triangle'} | variation: QQQ -> GLD.
Why it might work: chart patterns mark where many traders place orders and stops, so breaks of those levels can run.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 18159
    rule = 'pa_chart_pattern'
    symbols = ['GLD']
    timeframe = '15m'
    flat_overnight = True
    params = {'pattern': 'asc_triangle'}
    description = "Classic chart patterns from confirmed swing points (Lo, Mamaysky & Wang 2000 definitions; Bulkowski, (intraday bars, flat at the close) QQQ on 15m bars, settings {'pattern': 'asc_triangle'} | variation: QQQ -> GLD."
    source = 'see docstring'
