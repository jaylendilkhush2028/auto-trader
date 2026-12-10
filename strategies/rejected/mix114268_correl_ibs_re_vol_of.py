"""Backlog idea #114268 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix41404_correlation_regime; sp1_ibs_reversion_21425; sp9_vol_of_vol_regime_106651.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114268
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix41404_correlation_regime; sp1_ibs_reversion_21425; sp9_vol_of_vol_regime_106651."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY", "IWM", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "XLK", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 8, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'vol_of_vol_regime', 'symbols': ['IWM', 'XLK', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'GLD', 'vol_n': 5, 'vv_n': 126, 'kind': 'dlog', 'lookback': 504, 'q': 0.6, 'mode': 'scale', 'target': 0.75, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': False}
    overlays = []
