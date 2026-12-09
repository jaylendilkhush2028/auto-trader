"""Backlog idea #39463 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22261; sp1_ibs_reversion_19014; sp1_ratio_regime_23169 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39463
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22261; sp1_ibs_reversion_19014; sp1_ratio_regime_23169 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "IEF", "SHY", "SPY", "QLD", "XLI", "XLU", "QQQ"]
    trade_symbols = ["XLK", "SHY", "QLD", "QQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'SHY', 'SPY'], 'params': {'leader': 'LQD', 'n': 45, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 94, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol']
