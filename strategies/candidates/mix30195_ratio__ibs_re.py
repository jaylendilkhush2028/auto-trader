"""Backlog idea #30195 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: evo16826_c5_ov_kelly_ratio_xli_xlu_50_qqq; sp1_ibs_reversion_19057.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30195
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: evo16826_c5_ov_kelly_ratio_xli_xlu_50_qqq; sp1_ibs_reversion_19057."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY", "UPRO"]
    trade_symbols = ["QQQ", "IEF", "UPRO"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['UPRO', 'SPY'], 'params': {'entry': 0.158, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO']}], 'risk_parity': False}
    overlays = []
