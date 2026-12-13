"""Backlog idea #326870 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp16_policy_stance_regime_192537; sp14_correlation_regime_166978 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 326870
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp16_policy_stance_regime_192537; sp14_correlation_regime_166978 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SHY", "BIL", "QLD", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "TQQQ", "SPY"]
    trade_symbols = ["QLD", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'QLD', 'GLD'], 'params': {'gauge': 'front', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 252, 'signal': 'pct', 'thr': 0.2, 'lookback': 504, 'scale': False, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = ['crash_vol']
