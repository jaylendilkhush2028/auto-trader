"""Backlog idea #85347 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto57771_correlation_regime; sp1_lead_lag_23682; sp2_grid_ladder_36330.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85347
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto57771_correlation_regime; sp1_lead_lag_23682; sp2_grid_ladder_36330."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY", "HYG", "IEF", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.7, 'trend': 400, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'grid_ladder', 'symbols': ['TQQQ'], 'params': {'n': 14, 'levels': 4}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
