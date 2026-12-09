"""Backlog idea #47778 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp4_ibs_reversion_43586; sp1_lead_lag_21713; g_breadth_multi_200_50_tqqq_ief; sp1_correlation_regime_29606.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47778
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp4_ibs_reversion_43586; sp1_lead_lag_21713; g_breadth_multi_200_50_tqqq_ief; sp1_correlation_regime_29606."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "HYG", "TLT", "SPY", "IEF", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH"]
    trade_symbols = ["XLK", "IEF", "TQQQ", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.147, 'exit': 0.4, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 21, 'lookback': 126, 'q': 0.7, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': True}
    overlays = []
