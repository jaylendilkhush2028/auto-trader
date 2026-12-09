"""Backlog idea #4157 (zscore_reversion). Generated from research/backlog.jsonl.

Buy SMH 1.5 std below its 10-day mean, sell at the mean
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4157
    family = "zscore_reversion"
    description = "Buy SMH 1.5 std below its 10-day mean, sell at the mean"
    source = "Lo & MacKinlay, 'When are contrarian profits due to stock market overreaction?' (RFS 1990) https://doi.org/10.1093/rfs/3.2.175"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'n': 10, 'entry': 1.5, 'trend': 200}
    overlays = []
