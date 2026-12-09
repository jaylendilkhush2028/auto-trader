"""Backlog idea #16445 (intraday_pa_fib_rule, 1h bars). Generated from research/backlog.jsonl.

Fibonacci rules on the last confirmed swing (at least min_atr ATR long). (intraday bars, flat at the close) SPY on 1h bars, settings {'mode': 'ote', 'lo': 0.62, 'hi': 0.79, 'short': True}.
Why it might work: chart patterns mark where many traders place orders and stops, so breaks of those levels can run.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16445
    rule = 'pa_fib_rule'
    symbols = ['SPY']
    timeframe = '1h'
    flat_overnight = True
    params = {'mode': 'ote', 'lo': 0.62, 'hi': 0.79, 'short': True}
    description = "Fibonacci rules on the last confirmed swing (at least min_atr ATR long). (intraday bars, flat at the close) SPY on 1h bars, settings {'mode': 'ote', 'lo': 0.62, 'hi': 0.79, 'short': True}."
    source = 'see docstring'
