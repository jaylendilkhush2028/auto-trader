"""Backlog idea #47750 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ratio_regime_23488; g_lrs_qqq_150_tqqq_tlt.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47750
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ratio_regime_23488; g_lrs_qqq_150_tqqq_tlt."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "SPY", "GLD", "UPRO", "QQQ", "TQQQ", "TLT"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'UPRO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'TLT'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
