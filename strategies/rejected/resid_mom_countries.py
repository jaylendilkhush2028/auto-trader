"""Backlog idea #105 (xs_residual_momentum). Generated from research/backlog.jsonl.

Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly on 18 country ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 105
    family = "xs_residual_momentum"
    description = "Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly on 18 country ETFs."
    source = "Blitz, Huij & Martens, 'Residual Momentum' (J. Empirical Finance 2011) https://doi.org/10.1016/j.jempfin.2011.01.003"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "SPY"]
    trade_symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    params = {'risky': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI']}
    overlays = []
