"""Backlog idea #519762 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp24_dispersion_rotation_497453; sp24_turbulence_regime_498219.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519762
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp24_dispersion_rotation_497453; sp24_turbulence_regime_498219."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "IWM", "HYG", "LQD", "TLT", "QLD", "SHY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SHY"]
    params = {'parts': [{'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'GLD', 'disp_n': 63, 'lookback': 252, 'q': 0.4, 'mom_n': 70, 'skip': 10, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'QLD', 'SHY'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 252, 'smooth': 10, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.6, 'risk_on': 'QLD', 'risk_off': 'SHY', 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
