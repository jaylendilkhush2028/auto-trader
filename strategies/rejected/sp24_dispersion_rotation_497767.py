"""Backlog idea #500004 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: GLD -> TLT; skip 5 -> 8; TLT -> SHY.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500004
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: GLD -> TLT; skip 5 -> 8; TLT -> SHY."
    source = "Sprint 24 variation of tested idea lap_f1a7a9096e3e_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "SPY", "IWM", "TLT", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'IWM', 'risk_off': 'SHY', 'disp_n': 10, 'lookback': 252, 'q': 0.6, 'mom_n': 252, 'skip': 8, 'top_k': 3, 'high_mode': 'off', 'rev_n': 315, 'freq': 'M'}
    overlays = ['vol_target']
