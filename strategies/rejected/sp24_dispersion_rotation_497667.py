"""Backlog idea #499904 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: UPRO -> QLD; q 0.3 -> 0.24; SHY -> TLT.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499904
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: UPRO -> QLD; q 0.3 -> 0.24; SHY -> TLT."
    source = "Sprint 24 variation of tested idea lap_3e8c072e407d_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IWM", "SHY", "UPRO", "QLD", "TLT"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'TLT', 'disp_n': 63, 'lookback': 1260, 'q': 0.24, 'mom_n': 126, 'skip': 5, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}
    overlays = ['market_trend']
