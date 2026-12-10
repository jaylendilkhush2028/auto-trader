"""Backlog idea #162942 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_xrt_20_upro_ief; sp8_correlation_regime_90692; sp1_ibs_reversion_19284.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 162942
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_xrt_20_upro_ief; sp8_correlation_regime_90692; sp1_ibs_reversion_19284."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "UPRO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "DIA", "TQQQ"]
    trade_symbols = ["UPRO", "IEF", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XRT', 'UPRO', 'IEF'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO', 'GLD', 'DIA'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 12, 'lookback': 252, 'q': 0.8, 'trend': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
