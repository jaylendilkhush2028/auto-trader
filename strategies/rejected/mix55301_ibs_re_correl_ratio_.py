"""Backlog idea #55301 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix54633_ibs_reversion; sp2_correlation_regime_34282; sp1_ratio_regime_22871.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55301
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix54633_ibs_reversion; sp2_correlation_regime_34282; sp1_ratio_regime_22871."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "SHY", "QLD"]
    trade_symbols = ["SMH", "UPRO", "IEF", "QLD", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.125, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['kelly'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 12, 'lookback': 252, 'q': 0.75, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'SHY', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
