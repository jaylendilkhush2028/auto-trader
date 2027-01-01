"""Backlog idea #434804 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp23_correlation_regime_432010; ix378153_ratio_regime; ix378220_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434804
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp23_correlation_regime_432010; ix378153_ratio_regime; ix378220_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "QQQ", "GLD", "SHY", "UPRO", "IEF", "SMH"]
    trade_symbols = ["QQQ", "UPRO", "GLD", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SPY', 'QQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 120, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'GLD', 'SHY', 'UPRO', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 62, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.135, 'exit': 0.7, 'max_hold': 20, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
