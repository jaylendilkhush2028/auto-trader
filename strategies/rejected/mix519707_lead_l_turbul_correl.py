"""Backlog idea #519707 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_hyg_20_tqqq_shy; sp24_turbulence_regime_498248; ix429360_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519707
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_hyg_20_tqqq_shy; sp24_turbulence_regime_498248; ix429360_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "QQQ", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "XLP", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'turbulence_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'lookback': 126, 'smooth': 5, 'rank_n': 252, 'off_q': 0.9, 'on_q': 0.9, 'risk_on': 'QLD', 'risk_off': 'XLP', 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLP']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
