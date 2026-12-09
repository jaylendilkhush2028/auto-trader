"""Backlog idea #30183 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: c5_ov_breakeven_ratio_xli_xlu_50_qqq; sp1_ibs_reversion_20558.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30183
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: c5_ov_breakeven_ratio_xli_xlu_50_qqq; sp1_ibs_reversion_20558."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "XLK"]
    trade_symbols = ["QQQ", "IEF", "XLK"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['breakeven'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'exit': 0.8}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
