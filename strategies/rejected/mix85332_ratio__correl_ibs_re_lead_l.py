"""Backlog idea #85332 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto57465_ratio_regime; auto57771_correlation_regime; ix56445_ibs_reversion; sp1_lead_lag_24382.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85332
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto57465_ratio_regime; auto57771_correlation_regime; ix56445_ibs_reversion; sp1_lead_lag_24382."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "SPY", "GLD", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "SHY", "HYG", "IEF", "SMH"]
    trade_symbols = ["TQQQ", "GLD", "SHY", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 62, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.7, 'trend': 400, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 6, 'trend': 0}, 'overlays': ['time_exit', 'scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SMH', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
