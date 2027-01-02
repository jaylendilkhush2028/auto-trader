"""Backlog idea #500013 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay crash_vol; drop overlay market_trend; add overlay market_trend.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500013
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay crash_vol; drop overlay market_trend; add overlay market_trend."
    source = "Sprint 24 variation of tested idea lap_f284e273ff2a_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'GLD', 'disp_n': 63, 'lookback': 756, 'q': 0.4, 'mom_n': 403, 'skip': 0, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 202, 'freq': 'M'}
    overlays = ['vol_target', 'atr_size', 'crash_vol', 'market_trend']
