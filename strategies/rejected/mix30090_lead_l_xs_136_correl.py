"""Backlog idea #30090 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_21806; g_m13612w_growth_k3_m; sp1_correlation_regime_29770.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30090
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_21806; g_m13612w_growth_k3_m; sp1_correlation_regime_29770."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "SHY", "GLD", "QQQ", "SMH", "XLY", "XLV", "IWM", "XLF", "XLE", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["XLK", "GLD", "QQQ", "SMH", "XLY", "XLV", "IWM"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'GLD'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'xs_13612w', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'params': {'top_k': 3, 'freq': 'M', 'abs_filter': False}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 252, 'q': 0.6, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
