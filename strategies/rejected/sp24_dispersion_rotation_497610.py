"""Backlog idea #499847 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 5 -> 4; add overlay market_trend.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499847
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: disp_n 5 -> 4; add overlay market_trend."
    source = "Sprint 24 variation of tested idea lap_9c0985f04ca8_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'IEF', 'disp_n': 4, 'lookback': 1260, 'q': 0.5, 'mom_n': 151, 'skip': 0, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}
    overlays = ['vol_target', 'market_trend']
