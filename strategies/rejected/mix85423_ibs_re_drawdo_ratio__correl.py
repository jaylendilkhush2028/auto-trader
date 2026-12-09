"""Backlog idea #85423 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20874; g_ddc_tqqq_10_20; g_ratio_eem_spy_50_tqqq_ief; sp1_correlation_regime_27579.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85423
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20874; g_ddc_tqqq_10_20; g_ratio_eem_spy_50_tqqq_ief; sp1_correlation_regime_27579."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "EEM", "SPY", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "UPRO", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.105, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.1, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': False}
    overlays = []
