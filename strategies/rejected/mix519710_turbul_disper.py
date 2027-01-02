"""Backlog idea #519710 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp24_turbulence_regime_498285; sp24_dispersion_rotation_497594.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519710
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp24_turbulence_regime_498285; sp24_dispersion_rotation_497594."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TLT", "GLD", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA"]
    trade_symbols = ["UPRO", "TLT", "DIA", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'UPRO'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 252, 'smooth': 1, 'rank_n': 756, 'off_q': 0.8, 'on_q': 0.7, 'risk_on': 'UPRO', 'risk_off': 'TLT', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'GLD', 'DIA'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'GLD', 'disp_n': 63, 'lookback': 126, 'q': 0.2, 'mom_n': 70, 'skip': 5, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}, 'overlays': ['market_trend'], 'trade_symbols': ['DIA', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}], 'risk_parity': False}
    overlays = []
