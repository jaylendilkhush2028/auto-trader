"""Backlog idea #2558 (zscore_reversion). Generated from research/backlog.jsonl.

Buy SPY 2.0 std below its 10-day mean, sell at the mean
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2558
    family = "zscore_reversion"
    description = "Buy SPY 2.0 std below its 10-day mean, sell at the mean"
    source = "Lo & MacKinlay, 'When are contrarian profits due to stock market overreaction?' (RFS 1990) https://doi.org/10.1093/rfs/3.2.175"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 10, 'entry': 2.0, 'trend': 200}
    overlays = []
