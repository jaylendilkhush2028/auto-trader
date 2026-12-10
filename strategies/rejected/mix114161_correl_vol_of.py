"""Backlog idea #114161 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57239_correlation_regime; sp9_vol_of_vol_regime_106762.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114161
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57239_correlation_regime; sp9_vol_of_vol_regime_106762."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TQQQ", "SHY", "DIA", "SMH"]
    trade_symbols = ["TQQQ", "GLD", "SMH", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'vol_of_vol_regime', 'symbols': ['DIA', 'SMH', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'SMH', 'risk_off': 'SHY', 'vol_n': 5, 'vv_n': 21, 'kind': 'cv', 'lookback': 1260, 'q': 0.85, 'mode': 'scale', 'target': 1.0, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': False}
    overlays = []
