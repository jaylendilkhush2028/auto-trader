"""Backlog idea #76173 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lrs_qqq_150_tqqq_ief; sp2_correlation_regime_34253.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76173
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lrs_qqq_150_tqqq_ief; sp2_correlation_regime_34253."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "UPRO"]
    trade_symbols = ["TQQQ", "IEF", "UPRO", "SHY"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'IEF'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 10, 'lookback': 403, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': False}
    overlays = []
