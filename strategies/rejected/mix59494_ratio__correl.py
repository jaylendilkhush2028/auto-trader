"""Backlog idea #59494 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_ratio_xli_xlu_50_qld_ief; sp1_correlation_regime_29174.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59494
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_ratio_xli_xlu_50_qld_ief; sp1_correlation_regime_29174."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QLD", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "UPRO", "TLT"]
    trade_symbols = ["QLD", "IEF", "UPRO", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QLD', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}], 'risk_parity': True}
    overlays = []
