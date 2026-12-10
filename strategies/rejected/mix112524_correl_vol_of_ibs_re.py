"""Backlog idea #112524 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp2_correlation_regime_34423; sp9_vol_of_vol_regime_106580; sp4_ibs_reversion_43557.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 112524
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp2_correlation_regime_34423; sp9_vol_of_vol_regime_106580; sp4_ibs_reversion_43557."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "GLD", "TQQQ", "QLD"]
    trade_symbols = ["TQQQ", "GLD", "QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'vol_of_vol_regime', 'symbols': ['SPY', 'QLD', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'GLD', 'vol_n': 21, 'vv_n': 63, 'kind': 'cv', 'lookback': 1260, 'q': 0.85, 'mode': 'switch', 'target': 1.25, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 30, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
