"""Backlog idea #499794 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: TLT -> IEF; add overlay vol_target; UPRO -> SPY.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499794
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: TLT -> IEF; add overlay vol_target; UPRO -> SPY."
    source = "Sprint 24 variation of tested idea lap_a299f05a4049_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'IEF', 'disp_n': 63, 'lookback': 1260, 'q': 0.3, 'mom_n': 126, 'skip': 5, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = ['atr_filter', 'vol_target']
