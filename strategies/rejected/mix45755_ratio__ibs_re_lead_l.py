"""Backlog idea #45755 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto14025_ratio_regime; sp1_ibs_reversion_20604; sp1_lead_lag_22619.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45755
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto14025_ratio_regime; sp1_ibs_reversion_20604; sp1_lead_lag_22619."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLF", "XLU", "SPY", "GLD", "TQQQ", "HYG", "XLK", "SHY", "QLD"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLF', 'XLU', 'SPY', 'GLD', 'TQQQ'], 'params': {'num': 'XLF', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.4, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'QLD'], 'params': {'leader': 'HYG', 'n': 56, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
