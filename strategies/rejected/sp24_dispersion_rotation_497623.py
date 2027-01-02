"""Backlog idea #499860 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay crash_vol; q 0.3 -> 0.15.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499860
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: add overlay crash_vol; q 0.3 -> 0.15."
    source = "Sprint 24 variation of tested idea lap_cd1b5f17adc7_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'disp_n': 63, 'lookback': 1260, 'q': 0.15, 'mom_n': 126, 'skip': 2, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 806, 'freq': 'M'}
    overlays = ['market_trend', 'vol_target', 'crash_vol']
