"""Backlog idea #114222 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp6_amihud_regime_68191; sp5_correlation_regime_50047; sp8_dispersion_rotation_91471; sp1_ibs_reversion_19404.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114222
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp6_amihud_regime_68191; sp5_correlation_regime_50047; sp8_dispersion_rotation_91471; sp1_ibs_reversion_19404."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "DIA", "SHY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "GLD", "TLT", "QLD"]
    trade_symbols = ["TQQQ", "SHY", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'DIA', 'SHY', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 126, 'q': 0.75, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 1}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TLT', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'disp_n': 63, 'lookback': 1260, 'q': 0.3, 'mom_n': 126, 'skip': 2, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 1612, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
