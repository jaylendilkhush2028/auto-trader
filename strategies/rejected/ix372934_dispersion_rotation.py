"""Backlog idea #372934 (dispersion_rotation). Generated from research/backlog.jsonl.

Rotate into the strongest sectors only when sector returns are bunched together (low cross-sectional dispersion); when dispersion is high, hold the index, buy the laggards, or step aside | slight adjustment: mom_n 504 -> 403.
Why it might work: momentum pays when dispersion is low and tends to crash or reverse when dispersion spikes, so gating sector momentum by dispersion should keep its gains and skip its worst spells.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372934
    family = "dispersion_rotation"
    description = "Rotate into the strongest sectors only when sector returns are bunched together (low cross-sectional dispersion); when dispersion is high, hold the index, buy the laggards, or step aside | slight adjustment: mom_n 504 -> 403."
    source = "Stivers & Sun, 'Cross-sectional return dispersion and time variation in value and momentum premiums' (J. Financial and Quantitative Analysis 2010) https://doi.org/10.1017/S0022109010000384"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "SPY", "DIA"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'IEF', 'disp_n': 21, 'lookback': 756, 'q': 0.6, 'mom_n': 403, 'skip': 21, 'top_k': 3, 'high_mode': 'off', 'rev_n': 252, 'freq': 'M'}
    overlays = ['market_trend']
