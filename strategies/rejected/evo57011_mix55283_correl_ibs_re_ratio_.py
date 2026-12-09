"""Backlog idea #57011 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto53546_correlation_regime; sp1_ibs_reversion_20153; evo13438_g_ratio_xli_xlu_50_tqqq_ief | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57011
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto53546_correlation_regime; sp1_ibs_reversion_20153; evo13438_g_ratio_xli_xlu_50_tqqq_ief | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "GLD", "IWM", "QQQ", "TQQQ", "IEF", "SPY"]
    trade_symbols = ["QQQ", "GLD", "QLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'GLD', 'IWM', 'QQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 252, 'q': 0.75, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = ['crash_vol']
