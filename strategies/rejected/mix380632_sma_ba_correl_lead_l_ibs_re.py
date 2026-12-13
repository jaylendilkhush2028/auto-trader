"""Backlog idea #380632 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_band_tqqq_200_0p05; sp14_correlation_regime_167345; g_lead_lqd_63_qld_shy; sp16_ibs_reversion_188374.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 380632
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_band_tqqq_200_0p05; sp14_correlation_regime_167345; g_lead_lqd_63_qld_shy; sp16_ibs_reversion_188374."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "GLD", "DIA", "LQD", "QLD", "SHY"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "SHY"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO', 'GLD', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
