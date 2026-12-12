"""Backlog idea #174151 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp7_ibs_reversion_70539; sp5_correlation_regime_50122; sp13_dow_theory_regime_157634 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 174151
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp7_ibs_reversion_70539; sp5_correlation_regime_50122; sp13_dow_theory_regime_157634 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "IEF", "GLD", "SMH", "TLT", "IYT", "QLD", "SPY"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'IEF', 'GLD', 'SMH', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 158, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'dow_theory_regime', 'symbols': ['DIA', 'IYT', 'QLD', 'GLD'], 'params': {'industrials': 'DIA', 'transports': 'IYT', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 20, 'mode': 'either', 'ma': 200, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
