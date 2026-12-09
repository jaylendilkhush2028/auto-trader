"""Backlog idea #12950 (supertrend). Generated from research/backlog.jsonl.

[20 Supertrend] ATR(10) x 3 trailing band; long while the trend is up. On SPY (daily), settings {'n': 20, 'mult': 4.0}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12950
    family = "supertrend"
    description = "[20 Supertrend] ATR(10) x 3 trailing band; long while the trend is up. On SPY (daily), settings {'n': 20, 'mult': 4.0}."
    source = "Olivier Seban Supertrend; QuantifiedStrategies 'The Supertrend Indicator Backtested' https://quantifiedstrategies.substack.com/p/the-supertrend-indicator-backtested"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 20, 'mult': 4.0}
    overlays = []
