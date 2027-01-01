"""Backlog idea #428323 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp17_correlation_regime_202509; ix367597_anchor_52w; ix369489_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428323
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp17_correlation_regime_202509; ix367597_anchor_52w; ix369489_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD", "TLT", "SPY", "TQQQ", "SMH"]
    trade_symbols = ["TQQQ", "GLD", "IEF", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'GLD', 'TLT', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 70, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'anchor_52w', 'symbols': ['QQQ', 'TQQQ', 'IEF'], 'params': {'anchor': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'window': 252, 'hist': 1260, 'beta': 0.5, 'mode': 'rank', 'freq': 'W', 'lookback': 630, 'q': 0.4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.12, 'exit': 0.48, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
