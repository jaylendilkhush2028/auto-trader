"""Backlog idea #88744 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_ratio_xly_xlp_50_tqqq_ief; auto57394_lead_lag; ix83019_correlation_regime; sp1_ibs_reversion_20296 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 88744
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_ratio_xly_xlp_50_tqqq_ief; auto57394_lead_lag; ix83019_correlation_regime; sp1_ibs_reversion_20296 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "XLP", "TQQQ", "IEF", "HYG", "QQQ", "SHY", "SPY", "TLT", "XLK", "XLF", "XLE", "XLV", "XLI", "XLU", "XLB", "UPRO"]
    trade_symbols = ["TQQQ", "IEF", "UPRO"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'exit': 0.8, 'entry': 0.16}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
