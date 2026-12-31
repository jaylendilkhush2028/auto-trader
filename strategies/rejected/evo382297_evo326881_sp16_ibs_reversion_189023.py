"""Backlog idea #382297 (blend). Generated from research/backlog.jsonl.

ibs_reversion | sprint 16 (mean_reversion) variation: QQQ -> UPRO; UPRO -> TQQQ; exit 0.8 -> 0.99; drop overlay crash_vol; add overlay vol_target; drop overlay vol_target | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight) | mutation: add overlay (half size in high-volatility markets).
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 382297
    family = "blend"
    description = "ibs_reversion | sprint 16 (mean_reversion) variation: QQQ -> UPRO; UPRO -> TQQQ; exit 0.8 -> 0.99; drop overlay crash_vol; add overlay vol_target; drop overlay vol_target | mutation: blend with mix161360_ibs_re_correl_lead_l (equal weight) | mutation: add overlay (half size in high-volatility markets)."
    source = "Sprint 16 variation of tested idea lap_f43cc9df0a14_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "HYG", "SPY", "GLD"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.99}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 100, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol']
