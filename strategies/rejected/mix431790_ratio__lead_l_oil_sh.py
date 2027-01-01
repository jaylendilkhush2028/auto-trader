"""Backlog idea #431790 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix376582_ratio_regime; ix371121_lead_lag; ix372976_oil_shock_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431790
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix376582_ratio_regime; ix371121_lead_lag; ix372976_oil_shock_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "TLT", "UPRO", "LQD", "SHY", "TQQQ", "USO", "QLD"]
    trade_symbols = ["UPRO", "TLT", "TQQQ", "SHY", "QLD", "XLU"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'UPRO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 168, 'risk_on': ['UPRO'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['atr_filter'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'oil_shock_regime', 'symbols': ['USO', 'QLD', 'XLU'], 'params': {'oil': 'USO', 'risk_on': 'QLD', 'risk_off': 'XLU', 'n': 5, 'skip': 0, 'signal': 'pct', 'thr': 0.2, 'lookback': 403, 'scale': False, 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLU']}], 'risk_parity': False}
    overlays = []
