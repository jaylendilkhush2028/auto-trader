"""Backlog idea #55371 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_sma_tqqq_150_w; auto53591_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55371
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_sma_tqqq_150_w; auto53591_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "UPRO"]
    trade_symbols = ["TQQQ", "UPRO"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'max_hold': 6, 'exit': 0.56}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
