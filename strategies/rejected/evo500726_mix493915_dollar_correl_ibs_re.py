"""Backlog idea #500726 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto489981_dollar_cycle_regime; ix432922_correlation_regime; ix493211_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500726
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto489981_dollar_cycle_regime; ix432922_correlation_regime; ix493211_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UUP", "SMH", "IEF", "SPY", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "TQQQ", "UPRO"]
    trade_symbols = ["SMH", "SHY", "TQQQ", "UPRO"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY', 'SHY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 303, 'signal': 'pct', 'thr': 0.15, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 6, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.3, 'exit': 0.35, 'max_hold': 2, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
