"""Backlog idea #81884 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_correlation_regime_34690; ix43774_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81884
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_correlation_regime_34690; ix43774_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "TQQQ", "LQD"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 189, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
