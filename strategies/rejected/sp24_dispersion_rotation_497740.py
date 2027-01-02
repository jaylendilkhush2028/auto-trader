"""Backlog idea #499977 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: UPRO -> IWM; IWM -> SPY; SPY -> XLK.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499977
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: UPRO -> IWM; IWM -> SPY; SPY -> XLK."
    source = "Sprint 24 variation of tested idea lap_93ef6e9abd0f_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "TLT", "IWM"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'TLT', 'disp_n': 63, 'lookback': 1260, 'q': 0.3, 'mom_n': 126, 'skip': 6, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = []
