"""Backlog idea #4640 (zscore_reversion). Generated from research/backlog.jsonl.

Buy IWM 2.0 std below its 20-day mean, sell at the mean
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4640
    family = "zscore_reversion"
    description = "Buy IWM 2.0 std below its 20-day mean, sell at the mean"
    source = "Lo & MacKinlay, 'When are contrarian profits due to stock market overreaction?' (RFS 1990) https://doi.org/10.1093/rfs/3.2.175"
    symbols = ["IWM"]
    trade_symbols = []
    params = {'n': 20, 'entry': 2.0, 'trend': 200}
    overlays = []
