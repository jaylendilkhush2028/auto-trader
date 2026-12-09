"""Backlog idea #47784 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_correlation_regime_28029; sp1_lead_lag_23739.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47784
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_correlation_regime_28029; sp1_lead_lag_23739."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "GLD", "HYG", "QQQ", "IEF", "SPY", "DIA", "QLD"]
    trade_symbols = ["UPRO", "GLD", "QLD", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 15, 'lookback': 252, 'q': 0.7, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'DIA', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
