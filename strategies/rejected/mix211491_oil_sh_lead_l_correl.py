"""Backlog idea #211491 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp17_oil_shock_regime_204852; sp1_lead_lag_24053; sp1_correlation_regime_29410.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 211491
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp17_oil_shock_regime_204852; sp1_lead_lag_24053; sp1_correlation_regime_29410."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["USO", "QLD", "GLD", "LQD", "QQQ", "SHY", "DIA", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'oil_shock_regime', 'symbols': ['USO', 'QLD', 'GLD'], 'params': {'oil': 'USO', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 126, 'skip': 21, 'signal': 'ret', 'thr': 0.05, 'lookback': 504, 'scale': False, 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'DIA', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 126, 'q': 0.7, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
