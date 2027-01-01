"""Backlog idea #455737 (blend). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: max_hold 10 -> 6 | mutation: add overlay (only while SPY is above its 200-day) | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight) | mutation: add overlay (half size in high-volatility markets).
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 455737
    family = "blend"
    description = "ibs_reversion | slight adjustment: max_hold 10 -> 6 | mutation: add overlay (only while SPY is above its 200-day) | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight) | mutation: add overlay (half size in high-volatility markets)."
    source = "Sprint 10 variation of tested idea lap_73d5b0271432_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "HYG", "GLD"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 6, 'trend': 0}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 100, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol']
