"""Backlog idea #47767 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_23893; sp1_ratio_regime_23608.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47767
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_23893; sp1_ratio_regime_23608."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TQQQ", "EEM", "SHY", "SMH", "SSO"]
    trade_symbols = ["TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF', 'SHY', 'SMH', 'SSO', 'TQQQ'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
