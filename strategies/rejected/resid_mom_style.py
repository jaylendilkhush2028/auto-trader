"""Backlog idea #411 (xs_residual_momentum). Generated from research/backlog.jsonl.

Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly on US style ETFs (value/growth/size).
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 411
    family = "xs_residual_momentum"
    description = "Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly on US style ETFs (value/growth/size)."
    source = "Blitz, Huij & Martens, 'Residual Momentum' (J. Empirical Finance 2011) https://doi.org/10.1016/j.jempfin.2011.01.003"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY"]
    trade_symbols = []
    params = {}
    overlays = []
