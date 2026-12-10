"""Backlog idea #162912 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57358_lead_lag; sp2_correlation_regime_34294.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 162912
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57358_lead_lag; sp2_correlation_regime_34294."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "XLY", "TQQQ", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'XLY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 100, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
