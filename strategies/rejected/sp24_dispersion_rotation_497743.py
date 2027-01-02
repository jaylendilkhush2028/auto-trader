"""Backlog idea #499980 (dispersion_rotation). Generated from research/backlog.jsonl.

dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: IEF -> SHY; disp_n 5 -> 2; SHY -> IEF.
Why it might work: a nearby setting of a dispersion gated rotation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 499980
    family = "dispersion_rotation"
    description = "dispersion_rotation | sprint 24 (dispersion_gated_rotation) variation: IEF -> SHY; disp_n 5 -> 2; SHY -> IEF."
    source = "Sprint 24 variation of tested idea lap_9c0985f04ca8_dispersion_rotation (rule: dispersion_rotation)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "IEF"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'IEF', 'disp_n': 2, 'lookback': 1260, 'q': 0.5, 'mom_n': 151, 'skip': 0, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}
    overlays = ['vol_target']
