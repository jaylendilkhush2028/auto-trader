"""Backlog idea #499650 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: IWM -> QQQ; rev_n 315 -> 252; GLD -> SHY.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499650
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: IWM -> QQQ; rev_n 315 -> 252; GLD -> SHY."
    source = "Sprint 24 variation of tested idea lap_f1a7a9096e3e_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "SPY", "IWM", "QQQ", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'disp_n': 10, 'lookback': 252, 'q': 0.6, 'mom_n': 252, 'skip': 5, 'top_k': 3, 'high_mode': 'off', 'rev_n': 252, 'freq': 'M'}
    overlays = ['vol_target']
