"""Backlog idea #136625 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp7_ibs_reversion_70065; sp1_lead_lag_23963; auto57552_correlation_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 136625
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp7_ibs_reversion_70065; sp1_lead_lag_23963; auto57552_correlation_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "HYG", "TLT", "SPY", "IEF", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD"]
    trade_symbols = ["XLK", "TQQQ", "IEF", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.3, 'exit': 0.512, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 75, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
