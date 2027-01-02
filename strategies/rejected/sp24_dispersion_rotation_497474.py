"""Backlog idea #499711 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: q 0.6 -> 0.75; disp_n 5 -> 6; SSO -> UPRO.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499711
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: q 0.6 -> 0.75; disp_n 5 -> 6; SSO -> UPRO."
    source = "Sprint 24 variation of tested idea lap_736a2fc35ec6_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "SPY", "UPRO"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'disp_n': 6, 'lookback': 252, 'q': 0.75, 'mom_n': 63, 'skip': 21, 'top_k': 1, 'high_mode': 'index', 'rev_n': 252, 'freq': 'W'}
    overlays = ['vol_target', 'market_trend']
