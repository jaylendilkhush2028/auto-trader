"""Backlog idea #39619 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_27770; auto14025_ratio_regime; sp1_ibs_reversion_21013; sp1_lead_lag_22710.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39619
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_27770; auto14025_ratio_regime; sp1_ibs_reversion_21013; sp1_lead_lag_22710."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SPY", "GLD", "SMH", "LQD", "QQQ", "IEF"]
    trade_symbols = ["TQQQ", "GLD", "SMH", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 504, 'q': 0.7, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ratio_regime', 'symbols': ['XLF', 'XLU', 'SPY', 'GLD', 'TQQQ'], 'params': {'num': 'XLF', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.105, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
