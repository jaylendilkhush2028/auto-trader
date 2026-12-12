"""Backlog idea #325431 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214419; g_lead_xrt_20_tqqq_ief; sp14_correlation_regime_167345.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325431
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214419; g_lead_xrt_20_tqqq_ief; sp14_correlation_regime_167345."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "GLD", "XRT", "TQQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "DIA"]
    trade_symbols = ["SPY", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD'], 'params': {'on': 'SPY', 'trend': 600, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 151}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XRT', 'TQQQ', 'IEF'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO', 'GLD', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
