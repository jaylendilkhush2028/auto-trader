"""Backlog idea #211364 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp17_oil_shock_regime_204778; sp1_ibs_reversion_21058; sp5_correlation_regime_50122.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 211364
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp17_oil_shock_regime_204778; sp1_ibs_reversion_21058; sp5_correlation_regime_50122."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["USO", "QLD", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "IEF", "GLD", "SMH", "TLT"]
    trade_symbols = ["QLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'oil_shock_regime', 'symbols': ['USO', 'QLD'], 'params': {'oil': 'USO', 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 10, 'skip': 10, 'signal': 'pct', 'thr': 0.2, 'lookback': 756, 'scale': False, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'IEF', 'GLD', 'SMH', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 158, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
