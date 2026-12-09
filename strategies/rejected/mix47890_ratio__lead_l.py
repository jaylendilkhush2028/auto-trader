"""Backlog idea #47890 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto14186_ratio_regime; sp1_lead_lag_24053.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47890
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto14186_ratio_regime; sp1_lead_lag_24053."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SLV", "GLD", "SPY", "IEF", "SHY", "UPRO", "LQD", "QQQ", "DIA", "TQQQ"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SLV', 'GLD', 'SPY', 'IEF', 'SHY', 'UPRO'], 'params': {'num': 'SLV', 'den': 'GLD', 'n': 100, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'DIA', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
