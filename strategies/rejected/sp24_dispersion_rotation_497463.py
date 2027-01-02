"""Backlog idea #499700 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 63 -> 44; drop overlay vol_target; SHY -> TLT.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499700
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: mom_n 63 -> 44; drop overlay vol_target; SHY -> TLT."
    source = "Sprint 24 variation of tested idea lap_cfa6982bad4b_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'TLT', 'disp_n': 21, 'lookback': 1260, 'q': 0.3, 'mom_n': 44, 'skip': 5, 'top_k': 2, 'high_mode': 'reversal', 'rev_n': 126, 'freq': 'W'}
    overlays = ['market_trend']
