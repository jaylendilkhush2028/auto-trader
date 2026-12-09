"""Backlog idea #59466 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp4_ibs_reversion_43557; sp1_ratio_regime_23091; auto57208_sma_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59466
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp4_ibs_reversion_43557; sp1_ratio_regime_23091; auto57208_sma_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLI", "XLU", "QQQ", "TLT", "SHY", "QLD", "IEF"]
    trade_symbols = ["TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 30, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'SHY', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 52, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'IEF', 'SHY'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
