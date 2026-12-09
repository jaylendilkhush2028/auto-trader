"""Backlog idea #38794 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_21926; sp1_markov_chain_25443; sp1_correlation_regime_29007.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38794
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_21926; sp1_markov_chain_25443; sp1_correlation_regime_29007."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TLT", "SMH", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["XLK", "TLT", "SMH", "QQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'markov_chain', 'symbols': ['SMH'], 'params': {'thr': 0.44, 'window': 625}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'IEF', 'n': 10, 'lookback': 252, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
