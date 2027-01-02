"""Backlog idea #499915 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: XLK -> UPRO; UPRO -> XLY; q 0.7 -> 0.875.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499915
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: XLK -> UPRO; UPRO -> XLY; q 0.7 -> 0.875."
    source = "Sprint 24 variation of tested idea lap_ef510fc09779_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "UPRO"]
    trade_symbols = ["XLY", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'cash', 'disp_n': 10, 'lookback': 252, 'q': 0.875, 'mom_n': 94, 'skip': 5, 'top_k': 3, 'high_mode': 'off', 'rev_n': 504, 'freq': 'M'}
    overlays = ['market_trend']
