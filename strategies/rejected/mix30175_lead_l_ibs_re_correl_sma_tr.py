"""Backlog idea #30175 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: auto13813_lead_lag; sp1_ibs_reversion_20916; sp1_correlation_regime_29908; g_sma_xlk_200_w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30175
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: auto13813_lead_lag; sp1_ibs_reversion_20916; sp1_correlation_regime_29908; g_sma_xlk_200_w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "IEF", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "SMH", "GLD", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.99, 'max_hold': 4, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 42, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'sma_trend', 'symbols': ['XLK'], 'params': {'n': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
