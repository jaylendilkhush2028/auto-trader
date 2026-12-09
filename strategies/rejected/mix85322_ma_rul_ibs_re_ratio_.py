"""Backlog idea #85322 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_ma_rule_62499; ix79372_ibs_reversion; sp1_ratio_regime_23647.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85322
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_ma_rule_62499; ix79372_ibs_reversion; sp1_ratio_regime_23647."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "XLI", "XLU", "SHY"]
    trade_symbols = ["QQQ", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'ma_rule', 'symbols': ['QQQ'], 'params': {'kind': 'sma', 'mode': 'cross', 'fast': 50, 'slow': 200, 'n': 30, 'pct': 0.024}, 'overlays': ['atr_filter'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.4, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['breakeven'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'SHY', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
