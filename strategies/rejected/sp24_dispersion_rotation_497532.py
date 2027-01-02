"""Backlog idea #499769 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: TLT -> GLD; drop overlay market_trend; disp_n 63 -> 32.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499769
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: TLT -> GLD; drop overlay market_trend; disp_n 63 -> 32."
    source = "Sprint 24 variation of tested idea lap_cd1b5f17adc7_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'disp_n': 32, 'lookback': 1260, 'q': 0.3, 'mom_n': 126, 'skip': 2, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 806, 'freq': 'M'}
    overlays = ['vol_target']
