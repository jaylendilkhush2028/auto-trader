"""Backlog idea #371180 (supertrend). Generated from research/backlog.jsonl.

[20 Supertrend] ATR(10) x 3 trailing band; long while the trend is up. On IWM (daily), settings as published | slight adjustment: market IWM -> TQQQ; n default -> 8.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371180
    family = "supertrend"
    description = "[20 Supertrend] ATR(10) x 3 trailing band; long while the trend is up. On IWM (daily), settings as published | slight adjustment: market IWM -> TQQQ; n default -> 8."
    source = "Olivier Seban Supertrend; QuantifiedStrategies 'The Supertrend Indicator Backtested' https://quantifiedstrategies.substack.com/p/the-supertrend-indicator-backtested"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'n': 8}
    overlays = []
