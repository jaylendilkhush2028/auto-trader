"""Backlog idea #441813 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix379935_sma_switch; sp23_correlation_regime_432137.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 441813
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix379935_sma_switch; sp23_correlation_regime_432137."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "GLD", "SPY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "IEF", "SHY", "SSO"]
    trade_symbols = ["TQQQ", "GLD", "SSO", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 192, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'SSO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': True}
    overlays = []
