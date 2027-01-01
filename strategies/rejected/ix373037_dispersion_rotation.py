"""Backlog idea #373037 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | slight adjustment: lookback 1260 -> 1575.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373037
    family = "dispersion_rotation"
    description = "dispersion_rotation | slight adjustment: lookback 1260 -> 1575."
    source = "Sprint 21 variation of tested idea lap_4ae5d827a2e5_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'disp_n': 50, 'lookback': 1575, 'q': 0.3, 'mom_n': 88, 'skip': 2, 'top_k': 5, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = ['scale_out', 'crash_vol']
