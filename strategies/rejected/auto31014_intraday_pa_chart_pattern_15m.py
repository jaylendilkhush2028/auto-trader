"""Backlog idea #31014 (intraday_pa_chart_pattern, 15m bars). Generated from research/backlog.jsonl.

Classic chart patterns from confirmed swing points (Lo, Mamaysky & Wang 2000 definitions; Bulkowski, (intraday bars, flat at the close) SPY on 15m bars, settings {'pattern': 'inverse_head_shoulders'} | variation: XLK -> SMH.
Why it might work: chart patterns mark where many traders place orders and stops, so breaks of those levels can run.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 31014
    rule = 'pa_chart_pattern'
    symbols = ['SMH']
    timeframe = '15m'
    flat_overnight = True
    params = {'pattern': 'inverse_head_shoulders'}
    description = "Classic chart patterns from confirmed swing points (Lo, Mamaysky & Wang 2000 definitions; Bulkowski, (intraday bars, flat at the close) SPY on 15m bars, settings {'pattern': 'inverse_head_shoulders'} | variation: XLK -> SMH."
    source = 'see docstring'
