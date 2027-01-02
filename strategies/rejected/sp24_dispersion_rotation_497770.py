"""Backlog idea #500007 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: DIA -> XLK; top_k 3 -> 2; mom_n 63 -> 50.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500007
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: DIA -> XLK; top_k 3 -> 2; mom_n 63 -> 50."
    source = "Sprint 24 variation of tested idea lap_447268f9904f_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'disp_n': 42, 'lookback': 101, 'q': 0.3, 'mom_n': 50, 'skip': 8, 'top_k': 2, 'high_mode': 'index', 'rev_n': 252, 'freq': 'M'}
    overlays = ['market_trend', 'time_exit']
