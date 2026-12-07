"""Backlog idea #741 (zscore_reversion). Generated from research/backlog.jsonl.

Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean (positions sized to 10% target volatility) on 18 country ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 741
    family = "zscore_reversion"
    description = "Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean (positions sized to 10% target volatility) on 18 country ETFs."
    source = "Lo & MacKinlay, 'When are contrarian profits due to stock market overreaction?' (RFS 1990) https://doi.org/10.1093/rfs/3.2.175"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
