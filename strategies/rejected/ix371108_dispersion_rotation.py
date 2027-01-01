"""Backlog idea #371108 (dispersion_rotation). Generated from research/backlog.jsonl.

Rotate into the strongest sectors only when sector returns are bunched together (low cross-sectional dispersion); when dispersion is high, hold the index, buy the laggards, or step aside | slight adjustment: rev_n 756 -> 1210.
Why it might work: momentum pays when dispersion is low and tends to crash or reverse when dispersion spikes, so gating sector momentum by dispersion should keep its gains and skip its worst spells.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371108
    family = "dispersion_rotation"
    description = "Rotate into the strongest sectors only when sector returns are bunched together (low cross-sectional dispersion); when dispersion is high, hold the index, buy the laggards, or step aside | slight adjustment: rev_n 756 -> 1210."
    source = "Stivers & Sun, 'Cross-sectional return dispersion and time variation in value and momentum premiums' (J. Financial and Quantitative Analysis 2010) https://doi.org/10.1017/S0022109010000384"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'disp_n': 63, 'lookback': 630, 'q': 0.3, 'mom_n': 126, 'skip': 5, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 1210, 'freq': 'M'}
    overlays = []
