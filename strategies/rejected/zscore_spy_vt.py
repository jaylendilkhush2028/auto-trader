"""Backlog idea #430 (zscore_reversion). Generated from research/backlog.jsonl.

Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean (positions sized to 10% target volatility) on SPY.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430
    family = "zscore_reversion"
    description = "Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean (positions sized to 10% target volatility) on SPY."
    source = "Lo & MacKinlay, 'When are contrarian profits due to stock market overreaction?' (RFS 1990) https://doi.org/10.1093/rfs/3.2.175"
    symbols = ["SPY"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
