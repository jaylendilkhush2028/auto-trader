"""Backlog idea #499754 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 21 -> 15; add overlay vol_target; q 0.6 -> 0.3.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499754
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 21 -> 15; add overlay vol_target; q 0.6 -> 0.3."
    source = "Sprint 24 variation of tested idea lap_67f2da490e3a_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'IEF', 'disp_n': 15, 'lookback': 756, 'q': 0.3, 'mom_n': 252, 'skip': 21, 'top_k': 3, 'high_mode': 'off', 'rev_n': 504, 'freq': 'M'}
    overlays = ['market_trend', 'atr_filter', 'vol_target']
