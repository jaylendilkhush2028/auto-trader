"""Backlog idea #208177 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21168; g_breadth_industries_200_50_tqqq_ief; sp14_dollar_cycle_regime_169344 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 208177
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21168; g_breadth_industries_200_50_tqqq_ief; sp14_dollar_cycle_regime_169344 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "UUP", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'TQQQ', 'GLD'], 'params': {'dollar': 'UUP', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 189, 'signal': 'pct', 'thr': 0.2, 'ma': 150, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
