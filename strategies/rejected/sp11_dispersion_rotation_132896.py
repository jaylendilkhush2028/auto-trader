"""Backlog idea #134675 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: disp_n 63 -> 32; UPRO -> SPY.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 134675
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 11 (dispersion_gated_rotation) variation: disp_n 63 -> 32; UPRO -> SPY."
    source = "Sprint 11 variation of tested idea lap_d7e9bfd533f5_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'SHY', 'disp_n': 32, 'lookback': 1260, 'q': 0.3, 'mom_n': 126, 'skip': 3, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 756, 'freq': 'M'}
    overlays = ['market_trend']
