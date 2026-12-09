"""Backlog idea #53232 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ratio_regime_24542; sp5_amihud_regime_51108.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53232
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ratio_regime_24542; sp5_amihud_regime_51108."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "GLD", "UPRO", "DIA", "TQQQ", "TLT"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'GLD', 'UPRO'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 80, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 42, 'lookback': 126, 'q': 0.9, 'mode': 'avoid', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
